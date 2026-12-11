# Vega-Lite encoding documentation (channels and field definitions)

- locator-scope: archived extract for src-uiviz-q4-vega-lite-encoding
- url: https://vega.github.io/vega-lite/docs/encoding.html
- fetched: 2026-12-12
- tier: T2 | kind: oss | credibility: 0.7
- sha256: 70248c07869d195ac6c7446a55f3206d52502ca196ba9f4e6d669bd19a79395f
- raw: docs/research/sources/raw/src-uiviz-q4-vega-lite-encoding.html | markdown: docs/research/sources/md/src-uiviz-q4-vega-lite-encoding.md

## Passage 1
- locator: "Channel Definition"

> Vega-Lite supports the following groups of encoding channels - Position Channels: `x` ,`y` ,`x2` ,`y2` ,`xError` ,`yError` ,`xError2` ,`yError2` - Position Offset Channels: `xOffset` ,`yOffset` - Polar Position Channels: `theta` ,`theta2` ,`radius` ,`radius2` - Geographic Position Channels: `longitude` ,`latitude` ,`longitude2` ,`latitude2` - Mark Property Channels: `angle` ,`color` (and`fill` /`stroke` ),`opacity` ,`fillOpacity` ,`strokeOpacity` ,`shape` ,`size` ,`strokeDash` ,`strokeWidth` - Text and Tooltip Channels: `text` ,`tooltip` - Hyperlink Channel: `href` - Description Channel: `description` - Level of Detail Channel: `detail` - Key Channel: `key` - Order Channel: `order` - Facet Channels: `facet` ,`row` ,`column` ## Channel Definition Each channel definition object must be one of the following: - Field definition, which describes the data field encoded by the channel. - Value definition, which describes an encoded constant visual value. - Datum definition, which describes a constant data value encoded via a scale. ### Field Definition ``` // Specification of a Single View { ..., "encoding": { // Encoding ...: { "field": ..., "type": ..., ... }, ... }, ... } ``` To encode a particular field in the data set with an encoding channel, the channel’s field definition must describe the `field` name and its data `type` .

## Passage 2
- locator: "Encoding specification example"

> The `encoding` property of a single view specification represents the mapping between encoding channels (such as `x` , `y` , or `color` ) and data fields, constant visual values, or constant data values (datum). ``` // Specification of a Single View { "data": ... , "mark": ... , "encoding": { // Encoding // Position Channels "x": ..., "y": ..., "x2": ..., "y2": ..., "xError": ..., "yError": ..., "xError2": ..., "yError2": ..., // Polar Position Channels "theta": ..., "radius": ..., "theta2": ..., "radius2": ..., // Geographic Position Channels "longitude": ..., "latitude": ..., "longitude2": ..., "latitude2": ..., // Mark Properties Channels "color": ..., "opacity": ..., "fillOpacity": ..., "strokeOpacity": ..., "strokeWidth": ..., "strokeDash": ..., "size": ..., "angle": ..., "shape": ..., // Text and Tooltip Channels "text": ..., "tooltip": ..., // Hyperlink Channel "href": ..., // Description Channel "description": ..., // Level of Detail Channel "detail": ..., // Key Channel "key": ..., // Order Channel "order": ..., // Facet Channels "facet": ..., "row": ..., "column": ...

## Claim

Vega-Lite separates marks from encoding channels (position, polar, geographic, color, size, angle, shape, text, tooltip), each bound to a field, constant value, or datum through a scale.

## Stop

API documentation; it defines the grammar mechanics, not which encodings readers judge best (that evidence is src-uiviz-q1-heer-bostock-2010).

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion, whitespace collapsed.
