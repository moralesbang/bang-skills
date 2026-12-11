import { chargeLegacy } from "../checkout/legacy";

type Subscription = { customerId: string; cents: number };

// Corre el día 1 de cada mes.
export async function renewSubscriptions(due: Subscription[]) {
  for (const sub of due) {
    await chargeLegacy(sub.customerId, sub.cents);
  }
}
