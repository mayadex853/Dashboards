// Site-wide settings. Edit here, not in the templates.
export const site = {
  name: 'Ready and Done',
  url: 'https://readyanddone.co',
  tagline: 'Practical Printables for Home, Family & Everyday Life',
  motto: 'Less figuring it out. More getting it done.',
  etsyShop: 'https://www.etsy.com/shop/ReadyAndDone',
  // Optional public contact email. Leave '' to hide it and send people to Etsy messages.
  contactEmail: 'hello@readyanddone.co',
  // Email signup: paste the form action URL from your email provider (Kit, Mailchimp, Buttondown, etc.).
  // The form POSTs the email in a field named `emailField`. Leave action '' until a provider is connected.
  emailForm: {
    action: 'https://app.kit.com/forms/10328194/subscriptions',
    emailField: 'email_address', // Kit: email_address, Mailchimp: EMAIL, Buttondown: email
    extraFields: {} as Record<string, string>, // hidden fields some providers need
  },
};
