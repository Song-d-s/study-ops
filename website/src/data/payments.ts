// Everything the site needs to take payments through Dodo Payments. docs/PAYMENTS.md explains the setup.
// Product and business IDs are public: they appear in every checkout link. Never put an API key or a webhook
// secret in this file or anywhere else in website/, because all of it is sent to visitors.

/** The one switch. While false, the published site shows no checkout and says the plans aren't on sale yet. */
export const ON_SALE = false;

export type PaidPlan = 'pro' | 'teams';
export type Period = 'monthly' | 'yearly';
type Account = { business: string; products: Record<PaidPlan, Record<Period, string>> };

// Dodo keeps separate products for test and live mode, so each has its own IDs. REPLACE marks a missing one.
export const DODO: Record<'test' | 'live', Account> = {
  test: {
    business: 'bus_0Nussqz7LF90AHRaGPrxE',
    products: {
      pro: { monthly: 'pdt_0Nustlc4RuZHBF4gtFpOd', yearly: 'pdt_0NutQN9gx65sEtLE9N9jN' },
      teams: { monthly: 'pdt_0NutQgnkr0UWdgqHOeyQy', yearly: 'pdt_0NutR0SnBhWUUbI6PMJym' },
    },
  },
  live: {
    business: 'REPLACE_live_business',
    products: {
      pro: { monthly: 'REPLACE_live_pro_monthly', yearly: 'REPLACE_live_pro_yearly' },
      teams: { monthly: 'REPLACE_live_teams_monthly', yearly: 'REPLACE_live_teams_yearly' },
    },
  },
};

/** How many people a Teams checkout can be for. */
export const SEATS = { min: 2, start: 5, max: 500 };
