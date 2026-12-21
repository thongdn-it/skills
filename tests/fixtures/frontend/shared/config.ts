export function hasRequiredConfig(): boolean {
  return process.env.FIXTURE_REQUIRE_CONFIG !== 'true' || process.env.FIXTURE_ENABLED === 'true';
}
