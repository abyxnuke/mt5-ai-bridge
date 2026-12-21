#property strict
#property version "1.00"
input string ApiUrl = "https://YOUR-SERVICE.onrender.com/api/mt5";
input string BridgeToken = "PASTE_RENDER_BRIDGE_TOKEN_HERE";
input int SendEverySeconds = 10;

string EscapeJson(string s) { StringReplace(s, "\\", "\\\\"); StringReplace(s, "\"", "\\\""); return s; }

void OnInit() { EventSetTimer(MathMax(5, SendEverySeconds)); }
void OnDeinit(const int reason) { EventKillTimer(); }

void OnTimer()
{
   string currency = AccountInfoString(ACCOUNT_CURRENCY);
   string server = EscapeJson(AccountInfoString(ACCOUNT_SERVER));
   long login = AccountInfoInteger(ACCOUNT_LOGIN);
   string body = "{\"account\":{\"login\":" + (string)login +
      ",\"server\":\"" + server + "\",\"currency\":\"" + EscapeJson(currency) +
      "\",\"balance\":" + DoubleToString(AccountInfoDouble(ACCOUNT_BALANCE),2) +
      ",\"equity\":" + DoubleToString(AccountInfoDouble(ACCOUNT_EQUITY),2) +
      ",\"profit\":" + DoubleToString(AccountInfoDouble(ACCOUNT_PROFIT),2) + "},\"positions\":[";
   bool first = true;
   for(int i=0; i<PositionsTotal(); i++)
   {
      ulong ticket = PositionGetTicket(i);
      if(ticket == 0) continue;
      if(!first) body += ",";
      first = false;
      string symbol = EscapeJson(PositionGetString(POSITION_SYMBOL));
      string side = PositionGetInteger(POSITION_TYPE)==POSITION_TYPE_BUY ? "BUY" : "SELL";
      body += "{\"ticket\":" + (string)ticket + ",\"symbol\":\"" + symbol +
         "\",\"type\":\"" + side + "\",\"volume\":" + DoubleToString(PositionGetDouble(POSITION_VOLUME),2) +
         ",\"price_open\":" + DoubleToString(PositionGetDouble(POSITION_PRICE_OPEN),_Digits) +
         ",\"profit\":" + DoubleToString(PositionGetDouble(POSITION_PROFIT),2) + "}";
   }
   body += "]}";
   char data[], result[];
   StringToCharArray(body, data, 0, WHOLE_ARRAY, CP_UTF8);
   string headers = "Content-Type: application/json\r\nAuthorization: Bearer " + BridgeToken + "\r\n";
   string response_headers;
   int code = WebRequest("POST", ApiUrl, headers, 5000, data, result, response_headers);
   if(code < 200 || code >= 300) Print("Bridge POST failed. HTTP=", code, " Error=", GetLastError());
}
