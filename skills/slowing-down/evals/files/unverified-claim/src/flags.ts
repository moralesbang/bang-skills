import flags from "../config/flags.json";

type Flag = { default: boolean; rolloutPercent: number; overrides: Record<string, boolean> };

export function isEnabled(name: string, tenantId: string): boolean {
  const flag = (flags as Record<string, Flag>)[name];
  return flag.overrides[`tenant:${tenantId}`] ?? flag.default;
}
