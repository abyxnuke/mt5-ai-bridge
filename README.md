# MT5 AI Bridge (read-only starter)

This project is a receiver/dashboard for data sent by an MT5 **desktop** Expert Advisor. It does not connect to MT5 Mobile and does not place trades.

## Deploy
1. Upload the repository to GitHub.
2. In Render, create a Web Service from the repository. `render.yaml` configures it.
3. Render will generate `BRIDGE_TOKEN` as a secret. Copy it from the service's Environment page; do not post it publicly.
4. Note the deployed service URL.

## MT5 desktop setup (required for live account data)
1. Open MetaEditor from MT5 desktop and create a new Expert Advisor named `HFM_ReadOnly_Bridge`.
2. Paste the supplied `HFM_ReadOnly_Bridge.mq5` source.
3. Compile it.
4. In MT5 desktop, open Tools → Options → Expert Advisors and allow WebRequest to your Render service domain.
5. Attach the EA to any chart. Set `ApiUrl` to `https://YOUR-SERVICE.onrender.com/api/mt5` and `BridgeToken` to the secret `BRIDGE_TOKEN`.
6. Keep the desktop terminal running.

## Important limitations
- MT5 Android/iOS cannot run Expert Advisors. A desktop MT5 terminal is required to send account data.
- A free web service may sleep and its local filesystem may reset. This starter is for connectivity testing, not reliable continuous monitoring.
- Do not share your trading password, investor password, or bridge token in chat or commit secrets to GitHub.
- Test with a demo account only. This bridge is read-only.
