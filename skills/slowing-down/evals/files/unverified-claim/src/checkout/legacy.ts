export type ChargeResult = { ok: boolean; reference: string };

export async function chargeLegacy(customerId: string, cents: number): Promise<ChargeResult> {
  return { ok: cents > 0, reference: `legacy-${customerId}` };
}
