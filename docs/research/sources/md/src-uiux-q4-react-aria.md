React Aria is built around three core principles: **Accessibility**, **Internationalization**, and **Interactions**. Learn how to apply these tools to build high quality UIs that work for everyone, everywhere, and on every device.

## Accessibility

Accessible applications are usable by everyone, including people with disabilities. Accessibility benefits all users — not just those using assistive technologies — by improving efficiency, consistency, and usability.

React Aria provides built-in support for screen readers and keyboard navigation, following the WAI-ARIA and ARIA Authoring Practices guidelines. It supplies the correct semantics via ARIA roles and attributes, handles keyboard and pointer events, manages focus, and provides screen reader announcements. React Aria components are tested across a wide variety of devices, browsers, and screen readers.

Be sure to create an accessible visual design with meaningful labels, sufficient color contrast and hit target sizes, visible focus rings, and respect motion preferences. The WCAG guidelines are a good resource to reference when designing and building components with React Aria.

### Labeling

Most components should have a visible label, which is usually provided by rendering a `<Label>`

element within it. This is associated with the component automatically.

```
import {TextField, Label, Input} from 'react-aria-components/TextField';
<TextField>
<Label>First name</Label>
<Input />
</TextField>
```


When a component doesn't have a visible label, it must have an aria-label or aria-labelledby prop to provide an accessible name.

```
import {ProgressBar} from 'react-aria-components/ProgressBar';
<ProgressBar
aria-label="Processing" />
```


### Supported screen readers

React Aria is tested across a variety of devices, browsers, and screen readers.

- VoiceOver on macOS in Safari and Chrome
- JAWS on Windows in Firefox and Chrome
- NVDA on Windows in Firefox and Chrome
- VoiceOver on iOS
- TalkBack on Android in Chrome

### Automated testing

Automated accessibility testing tools sometimes catch false positives in React Aria. These are documented in our wiki.

## Internationalization

Localization is an important way to make your application usable by the widest number of people. React Aria includes localized strings for 30+ languages, handles dates and numbers in many calendar and numbering systems, and supports right-to-left interactions (e.g. keyboard navigation).

Make sure your design supports right-to-left layout, and adapts to different languages (e.g. using appropriate fonts). Modern CSS grid and flex layouts are automatically mirrored depending on the direction, and logical properties can be used to adapt margins, paddings, borders, etc.

### Setting the locale

React Aria automatically detects the user's current language by default. Use the `I18nProvider`

component to set the locale to a specific value. You should also set the `lang`

and `dir`

attributes on the root-most element of your application.

```
import {I18nProvider, useLocale} from 'react-aria-components/I18nProvider';
<I18nProvider locale="fr-FR">
<App />
</I18nProvider>
function App() {
let {locale, direction} = useLocale();
return (
<html lang={locale} dir={direction}>
{/* your app here */}
</html>
);
}
```


### Supported locales

- Arabic (United Arab Emirates) (
`ar-AE`

) - Bulgarian (Bulgaria) (
`bg-BG`

) - Chinese (Simplified) (
`zh-CN`

) - Chinese (Traditional) (
`zh-TW`

) - Croatian (Croatia) (
`hr-HR`

) - Czech (Czech Republic) (
`cs-CZ`

) - Danish (Denmark) (
`da-DK`

) - Dutch (Netherlands) (
`nl-NL`

) - English (Great Britain) (
`en-GB`

) - English (United States) (
`en-US`

) - Estonian (Estonia) (
`et-EE`

) - Finnish (Finland) (
`fi-FI`

) - French (Canada) (
`fr-CA`

) - French (France) (
`fr-FR`

) - German (Germany) (
`de-DE`

) - Greek (Greece) (
`el-GR`

) - Hebrew (Israel) (
`he-IL`

) - Hungarian (Hungary) (
`hu-HU`

) - Italian (Italy) (
`it-IT`

) - Japanese (Japan) (
`ja-JP`

) - Korean (Korea) (
`ko-KR`

) - Latvian (Latvia) (
`lv-LV`

) - Lithuanian (Lithuania) (
`lt-LT`

) - Norwegian (Norway) (
`nb-NO`

) - Polish (Poland) (
`pl-PL`

) - Portuguese (Portugal) (
`pt-PT`

) - Portuguese (Brazil) (
`pt-BR`

) - Romanian (Romania) (
`ro-RO`

) - Russian (Russia) (
`ru-RU`

) - Serbian (Serbia) (
`sr-SP`

) - Slovakian (Slovakia) (
`sk-SK`

) - Slovenian (Slovenia) (
`sl-SI`

) - Spanish (Spain) (
`es-ES`

) - Swedish (Sweden) (
`sv-SE`

) - Turkish (Turkey) (
`tr-TR`

) - Ukrainian (Ukraine) (
`uk-UA`

)

## Interactions

Modern web apps run on everything from desktops to mobile devices to TVs, with users interacting through mouse, touch, keyboard, and assistive technologies. React Aria normalizes these differences, delivering consistent “press”, “hover”, and “focus” behaviors across all browsers and input types.

React Aria components provide data attributes and render props to style these states:

`data-pressed`

– like the`:active`

pseudo class, but removed when the pointer is dragged off.`data-hovered`

– like`:hover`

, but not applied on touch devices, preventing sticky hover states.`data-focus-visible`

– like`:focus-visible`

, but not on input click or programmatic focus.

These states also come with corresponding events such as `onPress`

and `onHoverStart`

. To use these events in your own custom components, see hooks such as usePress, useHover, useMove, and useFocusRing.

Read our blog post series to learn more about the intricacies behind these interactions.

- Building a Button Part 1: Press Events
- Building a Button Part 2: Hover Interactions
- Building a Button Part 3: Keyboard Focus Behavior

Higher level interaction patterns such as selection and drag and drop are also built on top of these low level primitives.
