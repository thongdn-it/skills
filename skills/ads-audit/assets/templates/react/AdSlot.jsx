'use client';
import { useEffect, useRef } from 'react';
import { mountSlot } from '../web/slot.mjs';

// Keep load and allowed stable with useCallback in the parent.
export function AdSlot({ load, allowed, routeKey, reserveHeight = 250 }) {
  const container = useRef(null);
  useEffect(() => {
    if (!container.current) return;
    return mountSlot(container.current, { load, allowed, reserveHeight });
  }, [load, allowed, routeKey, reserveHeight]);
  return <div ref={container} />;
}
