::: {.flex-1 role="main"}
# Smithery\'s MCP Proxy and managed identity shut down on October 31 {#smitherys-mcp-proxy-and-managed-identity-shut-down-on-october-31 .pb-2 .font-bold .text-2xl .text-foreground .tracking-tight .md:text-3xl}

**On October 31, 2026, we\'re shutting down Smithery\'s connection
management services.** Smithery will remain as a public (non-proxied)
MCP registry.

Here\'s what that means for you:

## What stays {#what-stays .pt-4 .font-semibold .text-foreground .text-lg}

- [smithery.ai![](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld2JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9ImN1cnJlbnRDb2xvciIgc3Ryb2tlLXdpZHRoPSIyIiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiIGNsYXNzPSJsdWNpZGUgbHVjaWRlLWV4dGVybmFsLWxpbmsgbWwtMC41IGlubGluZSBzaXplLVswLjg1ZW1dIGFsaWduLVstMC4wNWVtXSIgYXJpYS1oaWRkZW49InRydWUiPjxwYXRoIGQ9Ik0xNSAzaDZ2NiIgLz48cGF0aCBkPSJNMTAgMTQgMjEgMyIgLz48cGF0aCBkPSJNMTggMTN2NmEyIDIgMCAwIDEtMiAySDVhMiAyIDAgMCAxLTItMlY4YTIgMiAwIDAgMSAyLTJoNiIgLz48L3N2Zz4=){.lucide
  .lucide-external-link .ml-0.5 .inline .size-[0.85em]
  .align-[-0.05em]}[ (opens in new
  tab)]{.sr-only}](https://smithery.ai){.font-normal .rounded-xs
  .underline .decoration-current/35 .underline-offset-4 .outline-none
  .transition-colors .hover:decoration-current .focus-visible:ring-3
  .focus-visible:ring-ring/50 .text-brand-text data-slot="link"
  target="_blank" rel="noopener noreferrer"}, as a public directory of
  MCP servers, now powered by
  [Arcade.dev![](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld2JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9ImN1cnJlbnRDb2xvciIgc3Ryb2tlLXdpZHRoPSIyIiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiIGNsYXNzPSJsdWNpZGUgbHVjaWRlLWV4dGVybmFsLWxpbmsgbWwtMC41IGlubGluZSBzaXplLVswLjg1ZW1dIGFsaWduLVstMC4wNWVtXSIgYXJpYS1oaWRkZW49InRydWUiPjxwYXRoIGQ9Ik0xNSAzaDZ2NiIgLz48cGF0aCBkPSJNMTAgMTQgMjEgMyIgLz48cGF0aCBkPSJNMTggMTN2NmEyIDIgMCAwIDEtMiAySDVhMiAyIDAgMCAxLTItMlY4YTIgMiAwIDAgMSAyLTJoNiIgLz48L3N2Zz4=){.lucide
  .lucide-external-link .ml-0.5 .inline .size-[0.85em]
  .align-[-0.05em]}[ (opens in new
  tab)]{.sr-only}](https://www.arcade.dev/?utm_source=smithery&utm_medium=referral&utm_content=announcement){.font-normal
  .rounded-xs .underline .decoration-current/35 .underline-offset-4
  .outline-none .transition-colors .hover:decoration-current
  .focus-visible:ring-3 .focus-visible:ring-ring/50 .text-brand-text
  data-slot="link" target="_blank" rel="noopener noreferrer"}
- A curated set of verified servers, whose registry pages will show
  direct MCP URLs (e.g. mcp.linear.app/mcp instead of linear.run.tools
  or server.smithery.ai/linear).

## What stops working on October 31 {#what-stops-working-on-october-31 .pt-4 .font-semibold .text-foreground .text-lg}

- Server URLs on run.tools and server.smithery.ai
- Smithery API, Connect, and Toolbox
- Smithery accounts and API keys
- The Smithery CLI and SDKs. We\'ll mark the current versions as
  deprecated.

## What to do before then {#what-to-do-before-then .pt-4 .font-semibold .text-foreground .text-lg}

- **Using a server yourself?** Switch to the vendor\'s official MCP URL.
  Smithery URLs stop working on October 31, and connecting through
  Smithery won\'t be possible after that. You can find the official URL
  on the server\'s page on
  [smithery.ai![](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld2JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9ImN1cnJlbnRDb2xvciIgc3Ryb2tlLXdpZHRoPSIyIiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiIGNsYXNzPSJsdWNpZGUgbHVjaWRlLWV4dGVybmFsLWxpbmsgbWwtMC41IGlubGluZSBzaXplLVswLjg1ZW1dIGFsaWduLVstMC4wNWVtXSIgYXJpYS1oaWRkZW49InRydWUiPjxwYXRoIGQ9Ik0xNSAzaDZ2NiIgLz48cGF0aCBkPSJNMTAgMTQgMjEgMyIgLz48cGF0aCBkPSJNMTggMTN2NmEyIDIgMCAwIDEtMiAySDVhMiAyIDAgMCAxLTItMlY4YTIgMiAwIDAgMSAyLTJoNiIgLz48L3N2Zz4=){.lucide
  .lucide-external-link .ml-0.5 .inline .size-[0.85em]
  .align-[-0.05em]}[ (opens in new
  tab)]{.sr-only}](https://smithery.ai){.font-normal .rounded-xs
  .underline .decoration-current/35 .underline-offset-4 .outline-none
  .transition-colors .hover:decoration-current .focus-visible:ring-3
  .focus-visible:ring-ring/50 .text-brand-text data-slot="link"
  target="_blank" rel="noopener noreferrer"}.
- **Want out-of-the-box MCPs like Gmail or Slack?** [That\'s what we
  build at
  Arcade![](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld2JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9ImN1cnJlbnRDb2xvciIgc3Ryb2tlLXdpZHRoPSIyIiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiIGNsYXNzPSJsdWNpZGUgbHVjaWRlLWV4dGVybmFsLWxpbmsgbWwtMC41IGlubGluZSBzaXplLVswLjg1ZW1dIGFsaWduLVstMC4wNWVtXSIgYXJpYS1oaWRkZW49InRydWUiPjxwYXRoIGQ9Ik0xNSAzaDZ2NiIgLz48cGF0aCBkPSJNMTAgMTQgMjEgMyIgLz48cGF0aCBkPSJNMTggMTN2NmEyIDIgMCAwIDEtMiAySDVhMiAyIDAgMCAxLTItMlY4YTIgMiAwIDAgMSAyLTJoNiIgLz48L3N2Zz4=){.lucide
  .lucide-external-link .ml-0.5 .inline .size-[0.85em]
  .align-[-0.05em]}[ (opens in new
  tab)]{.sr-only}](https://arcade.dev/?utm_source=smithery&utm_medium=referral&utm_content=announcement){.font-normal
  .rounded-xs .underline .decoration-current/35 .underline-offset-4
  .outline-none .transition-colors .hover:decoration-current
  .focus-visible:ring-3 .focus-visible:ring-ring/50 .text-brand-text
  data-slot="link" target="_blank" rel="noopener noreferrer"}.
- **Managing MCP connections for your own users?** You\'ll need a
  replacement before October 31. I\'m happy to help you figure out the
  right one, even if it isn\'t Arcade.

## If you\'re on a paid plan {#if-youre-on-a-paid-plan .pt-4 .font-semibold .text-foreground .text-lg}

We\'re refunding every charge since August 5 and cancelling your
subscription going forward. You won\'t be charged again. Refunds usually
show up within 5--10 business days.

If you want to talk through your setup or your migration, reach me at
ani \[at\] smithery \[dot\] ai.

Thank you for building with Smithery. It meant a lot to us.

Anirudh Kamath\
Cofounder, Smithery (now part of Arcade)
:::
