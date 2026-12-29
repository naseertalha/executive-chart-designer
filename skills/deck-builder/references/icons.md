# Icons

An icon shows the thing its label names. Use this list first. Names are from the icon set the kit installs.

| Group | Term and icon |
|---|---|
| Money | Cash, liquidity `cash-banknote`. Cash in and out `cash-move`. Debt `file-dollar`. Interest, cost of debt `receipt-dollar`. Bank, lender `building-bank`. Bond, share certificate `certificate`. Dividend `moneybag`. Share price `chart-candle`. Tax `receipt-tax`. Invoice `file-invoice`. Price `tag-dollar`. Profit report `report-money`. Cost `coins`. Budget `calculator` |
| Time | Hours `clock-hour-4`. Waiting time `hourglass`. Delay, schedule `calendar-time`. Payback date `calendar-dollar` |
| Documents and law | Contract, lease `contract`. Records `files`. Document check `file-search`. Accuracy check `zoom-check`. Law, regulation `gavel`. Report `report-analytics`. Wrong document `file-alert` |
| People | Staff `users`. Team `users-group`. New post `user-plus`. Post removed `user-minus`. Staff moved to other work `user-share`. Unused by staff `user-off`. Training `school`. Partnership `heart-handshake` |
| Risk | Warning `alert-triangle`. Security `shield-lock`. Data at risk `lock-open`. Cyber attack `bug`. Insurance `umbrella`. Failed payment `credit-card-off` |
| Technology | Software `apps`. Cloud `cloud-computing`. Server, data centre `server-2`. Database `database`. Data preparation `database-cog`. AI chip `cpu`. AI assistant `message-chatbot`. System set-up `settings-cog` |
| Aviation | Aircraft `plane`. Aircraft return `plane-arrival`. Aircraft delivery `plane-departure`. Helicopter `helicopter`. Airport `building-airport`. Fuel `gas-station`. Maintenance `tools` |
| Property and industry | Home `home`. Apartment block `building`. Offices `building-skyscraper`. Site `map-pin`. Construction `crane`, `backhoe`. Factory `building-factory-2`. Warehouse `building-warehouse`. Store `building-store`. Hospital `building-hospital`. Farm `tractor`. Mine `pick` |
| Transport and energy | Lorry `truck-delivery`. Ship `ship`. Train `train`. Solar panel `solar-panel`. Recycling `recycle`. Satellite `satellite` |
| Plans | Test `test-pipe`. Target `target`. Decision list `checkup-list`. Market map `map-2`. World `world` |

**Drawn in the kit, because the set has none:** a power pylon `X.pylon()`, a house with a euro sign, a jet engine, a grinding mill, a ladle and a metal coil, all through `X.icon(name, x, y, size, colour)` with the names `home-euro`, `jet-engine`, `grinding-mill`, `ladle` and `metal-coil`.

## Rules

1. Show the thing, never a play on the word: no drop for liquidity, no scales for balance, no bridge for a cash bridge, no key for "key metrics".
2. Test each icon before it is used. Cover the label and name the object. If that name does not lead the reader to the label, reject the icon.
3. If no icon shows the thing, draw the object in the same line style. Never settle for the nearest one.
4. A currency sign on an icon matches the currency on the page.
5. Record the test in `work.json` under `icons`: the label, the object shown, and whether it matches.

**Never:** `droplet` for liquidity, `percentage` for a ratio, `scale` for balance, `trending-up` or `chart-line` for any measure, `key` for "key figures", `arrow-back-up` for a buyback, `container` for a port, `stack-2` for metal.
