import 'package:flutter/widgets.dart';

abstract class SlotAdapter {
  Future<Object?> load(String placement);
  Widget render(Object ad);
  void dispose(Object ad);
}

class AdSlot extends StatefulWidget {
  final SlotAdapter adapter;
  final bool allowed;
  final String placement;
  const AdSlot({super.key, required this.adapter, required this.allowed,
    this.placement = "default"});

  @override
  State<AdSlot> createState() => _AdSlotState();
}

class _AdSlotState extends State<AdSlot> with WidgetsBindingObserver {
  Object? ad;
  int generation = 0;
  bool foreground = true;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
    final state = WidgetsBinding.instance.lifecycleState;
    foreground = state == null || state == AppLifecycleState.resumed;
    load();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    final next = state == AppLifecycleState.resumed;
    if (foreground == next) return;
    foreground = next;
    generation++;
    if (ad != null) widget.adapter.dispose(ad!);
    setState(() => ad = null);
    if (foreground) load();
  }

  Future<void> load() async {
    final current = ++generation;
    final adapter = widget.adapter;
    if (!widget.allowed || !foreground) return;
    try {
      final result = await adapter.load(widget.placement);
      if (result == null) return;
      if (!mounted || current != generation || !widget.allowed || !foreground) {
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
    if (oldWidget.allowed != widget.allowed || oldWidget.adapter != widget.adapter
        || oldWidget.placement != widget.placement) {
      generation++;
      if (ad != null) oldWidget.adapter.dispose(ad!);
      ad = null;
      load();
    }
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    generation++;
    if (ad != null) widget.adapter.dispose(ad!);
    super.dispose();
  }

  @override
  Widget build(BuildContext context) =>
      widget.allowed && foreground && ad != null ? widget.adapter.render(ad!) : const SizedBox.shrink();
}
