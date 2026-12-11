export async function chargeV2(customerId: string, cents: number) {
  return { ok: cents > 0, reference: `v2-${customerId}` };
}
