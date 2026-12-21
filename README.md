# MT5 AI Bridge (read-only)

A small FastAPI dashboard that receives account and open-position snapshots from the supplied MT5 **desktop** Expert Advisor. It is read-only: it cannot place, modify, or close trades.

## Deploy on Render

1. In Render, choose **New → Blueprint** (not Web Service).
2. Connect GitHub and select `abyxnuke/mt5-ai-bridge`, branch `main`.
3. Render reads `render.yaml` and creates the `mt5-ai-bridge` web service. Approve the Blueprint.
4. In the service's **Environment** page, confirm `BRIDGE_TOKEN` exists. Render generates it as a secret. Use **Reveal** or **Copy** there; do not put it in GitHub or send it in chat.
5. Wait for the first deploy to show **Live**, then open the service URL. Enter the same `BRIDGE_TOKEN` in the dashboard to unlock account data.

## Connect MT5 desktop (required for live data)

1. Open MT5 desktop on a Windows computer/VPS and open MetaEditor.
2. Create a new Expert Advisor named `HFM_ReadOnly_Bridge` and paste the contents of `HFM_ReadOnly_Bridge.mq5`.
3. Compile it in MetaEditor.
4. In MT5 desktop, go to **Tools → Options → Expert Advisors** and allow WebRequest to your Render service's base domain (for example, `https://mt5-ai-bridge.onrender.com`).
5. Attach the EA to a chart. Set `ApiUrl` to `https://YOUR-SERVICE.onrender.com/api/mt5` and `BridgeToken` to the Render `BRIDGE_TOKEN`.
6. Keep MT5 desktop running. The dashboard should then show live account snapshots and open positions.

## Important limitations and safety

- MT5 Android/iOS cannot run Expert Advisors. The mobile app alone cannot send account data; a desktop MT5 terminal must remain running.
- The free Render instance may sleep when idle, and its temporary local data can reset on restart. This is a connectivity/testing setup, not reliable 24/7 monitoring.
- The dashboard uses the bridge token to protect account data. Keep it private.
- Never share your trading password or investor password. Test with an HFM demo account only.
