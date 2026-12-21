import { hasRequiredConfig } from '../../../../../shared/config';

export const dynamic = 'force-dynamic';
export function GET() {
  if (!hasRequiredConfig()) return Response.json({ status: 'configuration missing' }, { status: 503 });
  return Response.json({ status: 'ok' });
}
