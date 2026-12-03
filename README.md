# xmemphis-xyz TapTap add-on repository

Home Assistant add-on repository with a fixed version of the TapTap add-on (Tigo optimizers monitoring without
the cloud, by sniffing the Tigo CCA ↔ TAP RS-485 bus).

[![Add repository](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fxmemphis-xyz%2Ftaptap)

Add-ons:

- [TapTap (fixed)](taptap/) – see [taptap/DOCS.md](taptap/DOCS.md)

## Credits and licenses

- Add-on based on [litinoveweedle/hassio-addons](https://github.com/litinoveweedle/hassio-addons) (Apache-2.0, see `LICENSE`)
- Bridge `taptap-mqtt.py` from [litinoveweedle/taptap-mqtt](https://github.com/litinoveweedle/taptap-mqtt)
  (GPL-3.0, see `taptap/rootfs/usr/bin/taptap/LICENSE.taptap-mqtt`), modified in this repository
- `taptap` binary built from [litinoveweedle/taptap](https://github.com/litinoveweedle/taptap), a fork of
  [willglynn/taptap](https://github.com/willglynn/taptap) (MIT)
