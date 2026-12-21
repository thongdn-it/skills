import type { ReactNode } from 'react';
export const metadata = { title: 'Fruit directory', description: 'Frontend skill fixture' };
export default function Layout({ children }: { children: ReactNode }) {
  return <html lang="en"><body>{children}</body></html>;
}
