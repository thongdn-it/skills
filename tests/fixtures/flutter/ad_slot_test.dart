import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';
import '../../../skills/ads-audit/assets/templates/flutter/ad_slot.dart';

class FakeAdapter implements SlotAdapter {
  int loads = 0;
  int disposed = 0;
  @override
  Future<Object?> load(String placement) async { loads++; return Object(); }
  @override
  Widget render(Object ad) => const Text('ad', textDirection: TextDirection.ltr);
  @override
  void dispose(Object ad) { disposed++; }
}

void main() {
  testWidgets('eligibility gates load and releases on withdrawal', (tester) async {
    final adapter = FakeAdapter();
    await tester.pumpWidget(AdSlot(adapter: adapter, allowed: false));
    expect(adapter.loads, 0);
    await tester.pumpWidget(AdSlot(adapter: adapter, allowed: true));
    await tester.pump();
    expect(find.text('ad'), findsOneWidget);
    await tester.pumpWidget(AdSlot(adapter: adapter, allowed: false));
    expect(find.text('ad'), findsNothing);
    expect(adapter.disposed, 1);
    await tester.pumpWidget(AdSlot(adapter: adapter, allowed: true, placement: 'a'));
    await tester.pump();
    final before = adapter.loads;
    await tester.pumpWidget(AdSlot(adapter: adapter, allowed: true, placement: 'b'));
    await tester.pump();
    expect(adapter.loads, before + 1);
    tester.binding.handleAppLifecycleStateChanged(AppLifecycleState.paused);
    await tester.pump();
    expect(adapter.disposed, greaterThan(1));
    tester.binding.handleAppLifecycleStateChanged(AppLifecycleState.resumed);
    await tester.pump();
    expect(find.text('ad'), findsOneWidget);
  });
}
