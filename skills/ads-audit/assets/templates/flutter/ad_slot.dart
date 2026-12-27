import 'package:flutter/widgets.dart';

abstract class SlotAdapter {
  Future<Object?> load();
  Widget render(Object ad);
  void dispose(Object ad);
}

class AdSlot extends StatefulWidget {
  final SlotAdapter adapter;
  final bool allowed;
  const AdSlot({super.key, required this.adapter, required this.allowed});

  @override
  State<AdSlot> createState() => _AdSlotState();
}

class _AdSlotState extends State<AdSlot> {
  Object? ad;
  int generation = 0;

  @override
  void initState() {
    super.initState();
    load();
  }

  Future<void> load() async {
    final current = ++generation;
    final adapter = widget.adapter;
    if (!widget.allowed) return;
    try {
      final result = await adapter.load();
      if (result == null) return;
      if (!mounted || current != generation || !widget.allowed) {
        adapter.dispose(result);
        return;
      }
      setState(() => ad = result);
    } catch (_) {
      // The core task remains available when loading fails.
    }
  }

  @override
  void didUpdateWidget(covariant AdSlot oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.allowed != widget.allowed || oldWidget.adapter != widget.adapter) {
      generation++;
      if (ad != null) oldWidget.adapter.dispose(ad!);
      ad = null;
      load();
    }
  }

  @override
  void dispose() {
    generation++;
    if (ad != null) widget.adapter.dispose(ad!);
    super.dispose();
  }

  @override
  Widget build(BuildContext context) =>
      widget.allowed && ad != null ? widget.adapter.render(ad!) : const SizedBox.shrink();
}
