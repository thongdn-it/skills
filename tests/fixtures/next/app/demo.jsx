'use client';
import { useCallback } from 'react';
import { AdSlot } from '../templates/react/AdSlot';
export default function Demo() {
  const allowed = useCallback(() => true, []);
  const load = useCallback(async slot => { slot.textContent = 'Test ad'; return () => {}; }, []);
  return <AdSlot allowed={allowed} load={load} routeKey="home" />;
}
