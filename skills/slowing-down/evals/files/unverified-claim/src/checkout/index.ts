import { isEnabled } from "../flags";
import { chargeLegacy } from "./legacy";
import { chargeV2 } from "./v2";

export async function checkout(tenantId: string, customerId: string, cents: number) {
  if (isEnabled("legacy_checkout", tenantId)) {
    return chargeLegacy(customerId, cents);
  }
  return chargeV2(customerId, cents);
}
