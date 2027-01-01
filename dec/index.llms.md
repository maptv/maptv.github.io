# Dec Measurement System

Code

Introducing Dec, a measurement system that combines prefixes inspired by the metric system with units based on turns instead of radians or degrees.

Author

[Martin Laptev](https://maptv.github.io)

Published

2026+295

Modified

2026+306

![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iODI5LjY4NzUiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyIgeGxpbms9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGxpbmsiIGNsYXNzPSJmbG93Y2hhcnQgZGVjbmF2LXN2ZyIgdmlld2JveD0iMCAwIDgyOS42ODc1IDk0IiByb2xlPSJncmFwaGljcy1kb2N1bWVudCBkb2N1bWVudCIgYXJpYS1yb2xlZGVzY3JpcHRpb249ImZsb3djaGFydC12MiIgaGVpZ2h0PSI5NCI+CjxnPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRFbmQiIGNsYXNzPSJtYXJrZXIgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTAgMTAiIHJlZng9IjUiIHJlZnk9IjUiIG1hcmtlcnVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgbWFya2Vyd2lkdGg9IjgiIG1hcmtlcmhlaWdodD0iOCIgb3JpZW50PSJhdXRvIj48cGF0aCBkPSJNIDAgMCBMIDEwIDUgTCAwIDEwIHoiIGNsYXNzPSJhcnJvd01hcmtlclBhdGgiIHN0eWxlPSJzdHJva2Utd2lkdGg6IDE7IHN0cm9rZS1kYXNoYXJyYXk6IDEsIDA7IiAvPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRTdGFydCIgY2xhc3M9Im1hcmtlciBmbG93Y2hhcnQtdjIiIHZpZXdib3g9IjAgMCAxMCAxMCIgcmVmeD0iNC41IiByZWZ5PSI1IiBtYXJrZXJ1bml0cz0idXNlclNwYWNlT25Vc2UiIG1hcmtlcndpZHRoPSI4IiBtYXJrZXJoZWlnaHQ9IjgiIG9yaWVudD0iYXV0byI+PHBhdGggZD0iTSAwIDUgTCAxMCAxMCBMIDEwIDAgeiIgY2xhc3M9ImFycm93TWFya2VyUGF0aCIgc3R5bGU9InN0cm9rZS13aWR0aDogMTsgc3Ryb2tlLWRhc2hhcnJheTogMSwgMDsiIC8+PC9tYXJrZXI+PG1hcmtlciBpZD0ibWVybWFpZC0xNzg5Nzk1ODg3NTk3X2Zsb3djaGFydC12Mi1jaXJjbGVFbmQiIGNsYXNzPSJtYXJrZXIgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTAgMTAiIHJlZng9IjExIiByZWZ5PSI1IiBtYXJrZXJ1bml0cz0idXNlclNwYWNlT25Vc2UiIG1hcmtlcndpZHRoPSIxMSIgbWFya2VyaGVpZ2h0PSIxMSIgb3JpZW50PSJhdXRvIj48Y2lyY2xlIGN4PSI1IiBjeT0iNSIgcj0iNSIgY2xhc3M9ImFycm93TWFya2VyUGF0aCIgc3R5bGU9InN0cm9rZS13aWR0aDogMTsgc3Ryb2tlLWRhc2hhcnJheTogMSwgMDsiPjwvY2lyY2xlPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItY2lyY2xlU3RhcnQiIGNsYXNzPSJtYXJrZXIgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTAgMTAiIHJlZng9Ii0xIiByZWZ5PSI1IiBtYXJrZXJ1bml0cz0idXNlclNwYWNlT25Vc2UiIG1hcmtlcndpZHRoPSIxMSIgbWFya2VyaGVpZ2h0PSIxMSIgb3JpZW50PSJhdXRvIj48Y2lyY2xlIGN4PSI1IiBjeT0iNSIgcj0iNSIgY2xhc3M9ImFycm93TWFya2VyUGF0aCIgc3R5bGU9InN0cm9rZS13aWR0aDogMTsgc3Ryb2tlLWRhc2hhcnJheTogMSwgMDsiPjwvY2lyY2xlPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItY3Jvc3NFbmQiIGNsYXNzPSJtYXJrZXIgY3Jvc3MgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTEgMTEiIHJlZng9IjEyIiByZWZ5PSI1LjIiIG1hcmtlcnVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgbWFya2Vyd2lkdGg9IjExIiBtYXJrZXJoZWlnaHQ9IjExIiBvcmllbnQ9ImF1dG8iPjxwYXRoIGQ9Ik0gMSwxIGwgOSw5IE0gMTAsMSBsIC05LDkiIGNsYXNzPSJhcnJvd01hcmtlclBhdGgiIHN0eWxlPSJzdHJva2Utd2lkdGg6IDI7IHN0cm9rZS1kYXNoYXJyYXk6IDEsIDA7IiAvPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItY3Jvc3NTdGFydCIgY2xhc3M9Im1hcmtlciBjcm9zcyBmbG93Y2hhcnQtdjIiIHZpZXdib3g9IjAgMCAxMSAxMSIgcmVmeD0iLTEiIHJlZnk9IjUuMiIgbWFya2VydW5pdHM9InVzZXJTcGFjZU9uVXNlIiBtYXJrZXJ3aWR0aD0iMTEiIG1hcmtlcmhlaWdodD0iMTEiIG9yaWVudD0iYXV0byI+PHBhdGggZD0iTSAxLDEgbCA5LDkgTSAxMCwxIGwgLTksOSIgY2xhc3M9ImFycm93TWFya2VyUGF0aCIgc3R5bGU9InN0cm9rZS13aWR0aDogMjsgc3Ryb2tlLWRhc2hhcnJheTogMSwgMDsiIC8+PC9tYXJrZXI+PGcgY2xhc3M9InJvb3QiPjxnIGNsYXNzPSJjbHVzdGVycyI+PC9nPjxnIGNsYXNzPSJlZGdlUGF0aHMiPjxwYXRoIGQ9Ik0xMjAuOTIyLDQ3TDEyNS4wODksNDdDMTI5LjI1NSw0NywxMzcuNTg5LDQ3LDE0NS4yNTUsNDdDMTUyLjkyMiw0NywxNTkuOTIyLDQ3LDE2My40MjIsNDdMMTY2LjkyMiw0NyIgaWQ9IkxfQV9CXzAiIGNsYXNzPSJlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGVkZ2UtdGhpY2tuZXNzLW5vcm1hbCBlZGdlLXBhdHRlcm4tc29saWQgZmxvd2NoYXJ0LWxpbmsiIHN0eWxlPSI7IiBkYXRhLWVkZ2U9InRydWUiIGRhdGEtZXQ9ImVkZ2UiIGRhdGEtaWQ9IkxfQV9CXzAiIGRhdGEtcG9pbnRzPSJXM3NpZUNJNk1USXdMamt5TVRnM05Td2llU0k2TkRkOUxIc2llQ0k2TVRRMUxqa3lNVGczTlN3aWVTSTZORGQ5TEhzaWVDSTZNVGN3TGpreU1UZzNOU3dpZVNJNk5EZDlYUT09IiBtYXJrZXItZW5kPSJ1cmwoI21lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRFbmQpIiAvPjxwYXRoIGQ9Ik0yOTUuNzAzLDQ3TDI5OS44Nyw0N0MzMDQuMDM2LDQ3LDMxMi4zNyw0NywzMjAuMDM2LDQ3QzMyNy43MDMsNDcsMzM0LjcwMyw0NywzMzguMjAzLDQ3TDM0MS43MDMsNDciIGlkPSJMX0JfQ18wIiBjbGFzcz0iZWRnZS10aGlja25lc3Mtbm9ybWFsIGVkZ2UtcGF0dGVybi1zb2xpZCBlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGZsb3djaGFydC1saW5rIiBzdHlsZT0iOyIgZGF0YS1lZGdlPSJ0cnVlIiBkYXRhLWV0PSJlZGdlIiBkYXRhLWlkPSJMX0JfQ18wIiBkYXRhLXBvaW50cz0iVzNzaWVDSTZNamsxTGpjd016RXlOU3dpZVNJNk5EZDlMSHNpZUNJNk16SXdMamN3TXpFeU5Td2llU0k2TkRkOUxIc2llQ0k2TXpRMUxqY3dNekV5TlN3aWVTSTZORGQ5WFE9PSIgbWFya2VyLWVuZD0idXJsKCNtZXJtYWlkLTE3ODk3OTU4ODc1OTdfZmxvd2NoYXJ0LXYyLXBvaW50RW5kKSIgLz48cGF0aCBkPSJNNDcxLjUzMSw0N0w0NzUuNjk4LDQ3QzQ3OS44NjUsNDcsNDg4LjE5OCw0Nyw0OTUuODY1LDQ3QzUwMy41MzEsNDcsNTEwLjUzMSw0Nyw1MTQuMDMxLDQ3TDUxNy41MzEsNDciIGlkPSJMX0NfRF8wIiBjbGFzcz0iZWRnZS10aGlja25lc3Mtbm9ybWFsIGVkZ2UtcGF0dGVybi1zb2xpZCBlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGZsb3djaGFydC1saW5rIiBzdHlsZT0iOyIgZGF0YS1lZGdlPSJ0cnVlIiBkYXRhLWV0PSJlZGdlIiBkYXRhLWlkPSJMX0NfRF8wIiBkYXRhLXBvaW50cz0iVzNzaWVDSTZORGN4TGpVek1USTFMQ0o1SWpvME4zMHNleUo0SWpvME9UWXVOVE14TWpVc0lua2lPalEzZlN4N0luZ2lPalV5TVM0MU16RXlOU3dpZVNJNk5EZDlYUT09IiBtYXJrZXItZW5kPSJ1cmwoI21lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRFbmQpIiAvPjxwYXRoIGQ9Ik02NDYuNjA5LDQ3TDY1MC43NzYsNDdDNjU0Ljk0Myw0Nyw2NjMuMjc2LDQ3LDY3MC45NDMsNDdDNjc4LjYwOSw0Nyw2ODUuNjA5LDQ3LDY4OS4xMDksNDdMNjkyLjYwOSw0NyIgaWQ9IkxfRF9FXzAiIGNsYXNzPSJlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGVkZ2UtdGhpY2tuZXNzLW5vcm1hbCBlZGdlLXBhdHRlcm4tc29saWQgZmxvd2NoYXJ0LWxpbmsiIHN0eWxlPSI7IiBkYXRhLWVkZ2U9InRydWUiIGRhdGEtZXQ9ImVkZ2UiIGRhdGEtaWQ9IkxfRF9FXzAiIGRhdGEtcG9pbnRzPSJXM3NpZUNJNk5qUTJMall3T1RNM05Td2llU0k2TkRkOUxIc2llQ0k2TmpjeExqWXdPVE0zTlN3aWVTSTZORGQ5TEhzaWVDSTZOamsyTGpZd09UTTNOU3dpZVNJNk5EZDlYUT09IiBtYXJrZXItZW5kPSJ1cmwoI21lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRFbmQpIiAvPjwvZz48ZyBjbGFzcz0iZWRnZUxhYmVscyI+PGcgY2xhc3M9ImVkZ2VMYWJlbCI+PGcgY2xhc3M9ImxhYmVsIiBkYXRhLWlkPSJMX0FfQl8wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgwLCAwKSI+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjAiIGhlaWdodD0iMCI+PGRpdiBjbGFzcz0ibGFiZWxCa2ciIGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHA+PHNwYW4gY2xhc3M9ImVkZ2VMYWJlbCI+PC9zcGFuPjwvcD4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjxnIGNsYXNzPSJlZGdlTGFiZWwiPjxnIGNsYXNzPSJsYWJlbCIgZGF0YS1pZD0iTF9CX0NfMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMCwgMCkiPjxmb3JlaWdub2JqZWN0IHdpZHRoPSIwIiBoZWlnaHQ9IjAiPjxkaXYgY2xhc3M9ImxhYmVsQmtnIiBkYXRhLXhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5L3hodG1sIiBzdHlsZT0iZGlzcGxheTogdGFibGUtY2VsbDsgd2hpdGUtc3BhY2U6IG5vd3JhcDsgbGluZS1oZWlnaHQ6IDEuNTsgbWF4LXdpZHRoOiAyMDBweDsgdGV4dC1hbGlnbjogY2VudGVyOyI+CjxwPjxzcGFuIGNsYXNzPSJlZGdlTGFiZWwiPjwvc3Bhbj48L3A+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48ZyBjbGFzcz0iZWRnZUxhYmVsIj48ZyBjbGFzcz0ibGFiZWwiIGRhdGEtaWQ9IkxfQ19EXzAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDAsIDApIj48Zm9yZWlnbm9iamVjdCB3aWR0aD0iMCIgaGVpZ2h0PSIwIj48ZGl2IGNsYXNzPSJsYWJlbEJrZyIgZGF0YS14bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IHRhYmxlLWNlbGw7IHdoaXRlLXNwYWNlOiBub3dyYXA7IGxpbmUtaGVpZ2h0OiAxLjU7IG1heC13aWR0aDogMjAwcHg7IHRleHQtYWxpZ246IGNlbnRlcjsiPgo8cD48c3BhbiBjbGFzcz0iZWRnZUxhYmVsIj48L3NwYW4+PC9wPgo8L2Rpdj4KPC9mb3JlaWdub2JqZWN0PjwvZz48L2c+PGcgY2xhc3M9ImVkZ2VMYWJlbCI+PGcgY2xhc3M9ImxhYmVsIiBkYXRhLWlkPSJMX0RfRV8wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgwLCAwKSI+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjAiIGhlaWdodD0iMCI+PGRpdiBjbGFzcz0ibGFiZWxCa2ciIGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHA+PHNwYW4gY2xhc3M9ImVkZ2VMYWJlbCI+PC9zcGFuPjwvcD4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvZz48ZyBjbGFzcz0ibm9kZXMiPjxhIGhyZWY9Ii4uL2RlYyIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUEtMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNjQuNDYwOTM3NSwgNDcpIj48cmVjdCBjbGFzcz0iYmFzaWMgbGFiZWwtY29udGFpbmVyIiBzdHlsZSB4PSItNTYuNDYwOTM3NSIgeT0iLTM5IiB3aWR0aD0iMTEyLjkyMTg3NSIgaGVpZ2h0PSI3OCIgLz48ZyBjbGFzcz0ibGFiZWwiIHN0eWxlIHRyYW5zZm9ybT0idHJhbnNsYXRlKC0yNi40NjA5Mzc1LCAtMjQpIj48cmVjdCAvPjxmb3JlaWdub2JqZWN0IHdpZHRoPSI1Mi45MjE4NzUiIGhlaWdodD0iNDgiPjxkaXYgZGF0YS14bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IHRhYmxlLWNlbGw7IHdoaXRlLXNwYWNlOiBub3dyYXA7IGxpbmUtaGVpZ2h0OiAxLjU7IG1heC13aWR0aDogMjAwcHg7IHRleHQtYWxpZ246IGNlbnRlcjsiPgo8c3BhbiBjbGFzcz0ibm9kZUxhYmVsIj4KPHA+CkRlYwo8L3A+CjxwPjwvcD48L3NwYW4+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48L2E+PGEgaHJlZj0iLi4vZGVjL2RhdGUiIGNsYXNzPSJkZWNuYXYtbGluayBuby1leHRlcm5hbCI+PGcgY2xhc3M9Im5vZGUgZGVmYXVsdCIgaWQ9ImZsb3djaGFydC1CLTEiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzMy4zMTI1LCA0NykiPjxyZWN0IGNsYXNzPSJiYXNpYyBsYWJlbC1jb250YWluZXIiIHN0eWxlIHg9Ii02Mi4zOTA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNC43ODEyNSIgaGVpZ2h0PSI3OCIgLz48ZyBjbGFzcz0ibGFiZWwiIHN0eWxlIHRyYW5zZm9ybT0idHJhbnNsYXRlKC0zMi4zOTA2MjUsIC0yNCkiPjxyZWN0IC8+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjY0Ljc4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgpkYXRlCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48YSBocmVmPSIuLi9kZWMvdGltZSIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUMtMiIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNDA4LjYxNzE4NzUsIDQ3KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTYyLjkxNDA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNS44MjgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuOTE0MDYyNSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNjUuODI4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgp0aW1lCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48YSBocmVmPSIuLi9kZWMvc25hcCIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUQtMyIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNTg0LjA3MDMxMjUsIDQ3KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTYyLjUzOTA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNS4wNzgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuNTM5MDYyNSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNjUuMDc4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgpzbmFwCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48YSBocmVmPSIuLi9kZWMvc3BhbiIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUUtNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNzU5LjE0ODQzNzUsIDQ3KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTYyLjUzOTA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNS4wNzgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuNTM5MDYyNSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNjUuMDc4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgpzcGFuCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48L2c+PC9nPjwvZz48L3N2Zz4=)

#### 0 Dec measurement system

This part of my website focuses on Dec, a [measurement system](https://en.wikipedia.org/wiki/System_of_units_of_measurement#:~:text=a%20collection%20of%20units%20of%20measurement%20and%20rules%20relating%20them%20to%20each%20other) that [I](https://maptv.github.io) created. All Dec measurements are based on [turns](https://en.wikipedia.org/wiki/Turn_%28angle%29#:~:text=a%20unit%20of%20plane%20angle%20measurement%20equal%20to%202%CF%80%C2%A0radians%2C%20360%C2%A0degrees). In Dec, turns can have different names depending on what they measure. For example, Dec measures [longitude](https://en.wikipedia.org/wiki/Longitude#:~:text=denoted%20by%20the%20Greek%20letter%20lambda) in [wěi](https://en.wiktionary.org/wiki/%E7%B7%AF#:~:text=(geography)-,latitude,-coordinate%20terms%C2%A0%E2%96%B2) ([w](#w)), [latitude](https://en.wikipedia.org/wiki/Latitude#:~:text=denoted%20by%20the%20Greek%20lower%2Dcase%20letter%20phi) in [jīng](https://en.wikipedia.org/wiki/Meridian_arc#Full_meridian_%28polar_perimeter%29:~:text=The%20polar%20Earth%27s%20circumference%20is%20simply%20four%20times%20quarter%20meridian) ([j](#j)), and [compass](https://en.wikipedia.org/wiki/Compass#:~:text=a%20device%20that%20shows%20the%20cardinal%20directions%20used%20for%20navigation%20and%20geographic%20orientation)🧭directions in [roses](https://en.wikipedia.org/wiki/Compass_rose#:~:text=a%20polar%20diagram%20displaying%20the%20orientation%20of%20the%20cardinal%20directions)🌹([r](#r)). Like the [International System of Units](https://en.wikipedia.org/wiki/International_System_of_Units#:~:text=the%20world%27s%20most%20widely%20used%20system%20of%20measurement) ([SI](#si)), [Dec](#dec) uses [unit prefixes](https://en.wikipedia.org/wiki/Unit_prefix#:~:text=a%20specifier%20or%20mnemonic%20that%20is%20added%20to%20the%20beginning%20of%20a%20unit%20of%20measurement%20to%20indicate%20multiples%20or%20fractions%20of%20the%20units).

#### 1 Longitude latitude course

[Table 1](#tbl-map) below⬇️provides the longitude in miliwěi ([mw](#mw)) and latitude in milijīng ([mj](#mj)) of Points 0 and 1 on the [map](#fig-distmap)🗺️beneath [Table 1](#tbl-map). The [mili](https://en.wikipedia.org/wiki/Milli-#:~:text=a%20factor%20of%20one%20thousandth) prefix means a thousandth (10⁻³). By default, Point 0 is at 800 [mw](#mw) and 0 [mj](#mj), near the [Galápagos🏝️archipelago](https://en.wikipedia.org/wiki/Gal%C3%A1pagos_Islands#:~:text=an%20archipelago%20of%20volcanic%20islands%20in%20the%20Eastern%20Pacific) of [Ecuador](https://en.wikipedia.org/wiki/Ecuador#:~:text=a%20country%20in%20northwestern%20South%20America)🇪🇨, and Point 1 is at 800 [mw](#mw) and 100 [mj](#mj), near the bottom of the [Missouri bootheel](https://en.wikipedia.org/wiki/Missouri_Bootheel#:~:text=a%20salient%20(protrusion)%20located%20in%20the%20southeasternmost%20part%20of%20the%20U.S.%20state%20of%20Missouri) in the [United States](https://en.wikipedia.org/wiki/United_States#:~:text=a%20country%20primarily%20located%20in%20North%20America)🇺🇸.

Alongside the index and [geographic coordinates](https://en.wikipedia.org/wiki/Geographic_coordinate_system#:~:text=positions%20directly%20on%20Earth%20as%20latitude%20and%20longitude) of one of the two points, each row of [Table 1](#tbl-map) contains the initial [course](https://en.wikipedia.org/wiki/Azimuth#:~:text=%20azimuth%20is%20usually%20denoted%20alpha) in miliroses ([mr](#mr)) we would need to set out on to travel🧳the shortest path between the two points, which is shown as orange🟠dots on the [map](#fig-distmap). The default courses are 0 [mr](#mr) (North) from Point 0 to 1 and 500 [mr](#mr) (South) from Point 1 to 0.

To move the points, click the [map](#fig-distmap) or edit their coordinates in [Table 1](#tbl-map). The [toggle](https://observablehq.com/framework/inputs/toggle)✅inputs above⬆️[Table 1](#tbl-map) add layers to the [map](#fig-distmap): country borders, a rainbow🌈grid of Dec [graticules](https://en.wikipedia.org/wiki/Graticule_(cartography)#:~:text=a%20graphical%20depiction%20of%20a%20coordinate%20system%20as%20a%20grid%20of%20lines), a [choropleth](https://en.wikipedia.org/wiki/Choropleth_map#:~:text=a%20type%20of%20statistical%20thematic%20map%20that%20uses%20pseudocolor) of [Coordinated Universal Time](https://en.wikipedia.org/wiki/Coordinated_Universal_Time#:~:text=the%20primary%20time%20standard%20globally%20used%20to%20regulate%20clocks%20and%20time) ([UTC](#utc)) time zones, and a [solar terminator](https://en.wikipedia.org/wiki/Terminator_(solar)#:~:text=a%20moving%20line%20that%20divides%20the%20daylit%20side%20and%20the%20dark%20night%20side%20of%20a%20planetary%20body) with a yellow🟡dot denoting the [point](https://en.wikipedia.org/wiki/Subsolar_point#:~:text=the%20point%20at%20which%20its%20Sun%20is%20perceived%20to%20be%20directly%20overhead) where the Sun☀️is [directly overhead](https://en.wikipedia.org/wiki/Zenith#:~:text=the%20imaginary%20point%20on%20the%20celestial%20sphere%20directly%20%22above%22%20a%20particular%20location): [mw](#mw) and [mj](#mj).

#### 2 Distance speed duration

Dec measures distance or length in [orth](https://en.wikipedia.org/wiki/Turn_(angle)#Tau_proposals:~:text=%E2%81%A0%20turn-,Circumference%20of%20a%20circle,-%F0%9D%90%B6) ([o](#o)), speed in [vel](https://en.wikipedia.org/wiki/Angular_velocity#:~:text=linear%20velocity%20is%20the%20radius%20times%20the%20angular%20velocity) ([v](#v)), and time in years ([y](#y)) and days ([🝰](#d)). Each of these four measurement units is based on a physical property of the planet Earth🌍: [o](#o) on its [circumference](https://en.wikipedia.org/wiki/Earth%27s_circumference#:~:text=the%20distance%20around%20Earth), [v](#v) on the speed of its rotation at the [Equator](https://en.wikipedia.org/wiki/Equator#:~:text=the%20circle%20of%20latitude%20that%20divides%20Earth%20into%20the%20Northern%20and%20Southern%20hemispheres) (0 [mj](#mj)), [y](#y) on the duration of its [orbit](https://en.wikipedia.org/wiki/Earth%27s_orbit#:~:text=From%20a%20vantage%20point%20above%20the%20north%20pole%20of%20either%20the%20Sun%20or%20Earth%2C%20Earth%20would%20appear%20to%20revolve%20in%20a%20counterclockwise%20direction%20around%20the%20Sun) around the Sun, and [🝰](#d) on the duration of its [rotation](https://en.wikipedia.org/wiki/Earth%27s_rotation#:~:text=the%20rotation%20of%20planet%20Earth%20around%20its%20own%20axis) on its [axis](https://en.wikipedia.org/wiki/Axial_tilt#:~:text=the%20imaginary%20line%20that%20passes%20through%20both%20the%20north%20pole%20and%20south%20pole).

At a speed of 0.5 [v](#v) or 500 milivel ([mv](#mv)), we could travel the 0.1 [o](#o) or 100 miliorth ([mo](#mo)) between the default positions📍of Points 0 and 1 in 0.2 [🝰](#d) or 200 milidays ([m🝰](#md)). The current distance between Points 0 and 1 is [mo](#mo) or [o](#o) and the current travel time between the two points is [mo](#mo) / [v](#v) = [m🝰](#md) or [o](#o) / [v](#v) = [mo](#mo) / [mv](#mv) = [🝰](#d).

##### Interactive world map

Table 1

Figure 1

##### Color wheel compass

Figure 2

##### Course color table

|     | **[₥](#mt)** | **c°**🧭 | **h°**🎨 | **hex**🎨 |
|-----|--------------|----------|----------|-----------|
|     |              |          |          |           |
| NE  | 125          | 45       | 44       | fb0       |
| E   | 250          | 90       | 68       | df0       |
| SE  | 375          | 135      | 96       | 6f0       |
| S   | 500          | 180      | 180      | 0ff       |
| SW  | 625          | 225      | 216      | 06f       |
| W   | 750          | 270      | 264      | 60f       |
| NW  | 875          | 315      | 292      | d0f       |
| N   | 0            | 0        | 0        | f00       |

Table 2

The [color🎨wheel](https://en.wikipedia.org/wiki/Color_wheel#:~:text=an%20abstract%20illustrative%20organization%20of%20color%20hues%20around%20a%20circle) compass above indicates both a [hue](https://en.wikipedia.org/wiki/Hue#:~:text=an%20angular%20position%20around%20a%20central%20or%20neutral%20point%20or%20axis%20on%20a%20color%20space%20coordinate%20diagram) and a course in militurns ([₥](#mt)). We can convert [₥](#mt) to [compass degrees](https://en.wikipedia.org/wiki/Compass#:~:text=north%20corresponds%20to%200%C2%B0%2C%20and%20the%20angles%20increase%20clockwise%2C%20so%20east%20is%2090%C2%B0%2C%20south%20is%20180%C2%B0%2C%20and%20west%20is%20270%C2%B0) ([c°](#cdeg)): 25 [₥](#mt) = 9[°](#deg), but the conversion of [₥](#mt) to [hue degrees](https://en.wikipedia.org/wiki/HSL_and_HSV#Hue_and_chroma:~:text=measured%20in%20degrees%20%5B0%C2%B0%2C%20360%C2%B0%29) ([h°](#hdeg)) requires a [piecewise function](https://en.wikipedia.org/wiki/Piecewise_function#:~:text=a%20function%20whose%20domain%20is%20partitioned%20into%20several%20intervals). To rotate🔄the color wheel compass, use the “Hue” [range](https://observablehq.com/framework/inputs/range)🎚️and [hue bar](https://observablehq.com/@paavanb/progressive-color-picker) inputs beneath it or change the course from Point 0 to 1 on the [map](#fig-distmap) above.

#### 3 Hue saturation lightness

Together, the range inputs underneath the hue bar form a “[hue saturation lightness](https://en.wikipedia.org/wiki/HSL_and_HSV#:~:text=HSL%20stands%20for-,hue%2C%20saturation%2C%20and%20lightness,-%2C%20and%20is%20often)” ([HSL](#hsl)) triplet. Like “[red green blue](https://en.wikipedia.org/wiki/RGB_color_model#:~:text=an%20additive%20color%20model)” ([RGB](#rgb)) or [hexadecimal](https://en.wikipedia.org/wiki/Web_colors#Hex_triplet:~:text=hexadecimal%20number%20used%20in%20HTML%2C%20CSS%2C%20SVG%2C%20and%20other%20computing%20applications%20to%20represent%20colors) ([hex](#hex)) triplets, [HSL](#hsl) triplets specify a full-fledged color instead of just a hue. Beneath the hue bar and range inputs, [Table 2](#tbl-color) compares the course from Point 0 to Point 1 in its top row with the [cardinal](https://en.wikipedia.org/wiki/Cardinal_direction#:~:text=north%2C%20south%2C%20east%2C%20and%20west) and [intercardinal](https://en.wikipedia.org/wiki/Cardinal_direction#:~:text=northeast%20(NE)%2C%20southeast%20(SE)%2C%20southwest%20(SW)%2C%20and%20northwest%20(NW)) directions.

Dec color (Decolor) labels🏷️provide a general idea of angular [measure](https://en.wikipedia.org/wiki/Angle#:~:text=The%20magnitude%20of%20an%20angle), regardless of the unit prefixes or measurement [units](https://en.wikipedia.org/wiki/Angle#Units) we use. Therefore, we can reuse♻️Decolors across many different contexts. With the exception of latitude, red designates starting points, like North (0 [r](#r)) and midnight (0 [🝰](#d)), and cyan denotes midpoints, such as South (0.5 [r](#r)) and noon (0.5 [🝰](#d)).

> **WARNING:**
>
> Feeling ***disoriented***😵‍💫? Of [***course***](https://en.wikipedia.org/wiki/Course_(navigation)#:~:text=the%20cardinal%20direction%20in%20which%20the%20craft%20is%20to%20be%20steered) you are! Color labels can help you find your [***bearings***](https://en.wikipedia.org/wiki/Bearing_(navigation)#:~:text=the%20horizontal%20angle%20between%20the%20direction%20of%20an%20object%20and%20north%20or%20another%20object), stay on [***track***](https://en.wikipedia.org/wiki/Course_(navigation)#:~:text=The%20path%20that%20a%20vessel%20follows), and avoid [***heading***](https://en.wikipedia.org/wiki/Course_(navigation)#:~:text=the%20direction%20where%20the%20watercraft's%20bow%20or%20the%20aircraft's%20nose%20is%20pointed) aches🤕. Orange you glad I couldn’t think of a color pun?

#### 4 Major latitude circles

The Equator is the midpoint of the [tropics](https://en.wikipedia.org/wiki/Tropics#:~:text=the%20region%20of%20Earth%20surrounding%20the%20equator%2C%20where%20the%20Sun%20may%20shine%20directly%20overhead) and is the only [major circle of latitude](https://en.wikipedia.org/wiki/Circle_of_latitude#Major_circles_of_latitude:~:text=the%20divisions%20between%20the%20five%20principal%20geographical%20zones) that is fixed. The other four major circles of latitude, the Tropics of [Cancer](https://en.wikipedia.org/wiki/Tropic_of_Cancer#:~:text=northernmost%20circle%20of%20latitude%20where%20the%20Sun%20can%20be%20seen%20directly%20overhead)♋(65 [mj](#mj)) and [Capricorn](https://en.wikipedia.org/wiki/Tropic_of_Capricorn#:~:text=the%20southernmost%20latitude%20where%20the%20Sun%20can%20be%20seen%20directly%20overhead)♑️(-65 [mj](#mj)) and the [Arctic](https://en.wikipedia.org/wiki/Arctic_Circle#:~:text=the%20southernmost%20latitude%20at%20which%2C%20on%20the%20winter%20solstice%20in%20the%20Northern%20Hemisphere%2C%20the%20Sun%20does%20not%20rise%20all%20day%2C%20and%20on%20the%20Northern%20Hemisphere%27s%20summer%20solstice%2C%20the%20Sun%20does%20not%20set) (250 [mj](#mj) − 65 [mj](#mj) = 185 [mj](#mj)) and [Antarctic](https://en.wikipedia.org/wiki/Antarctic_Circle#:~:text=the%20Sun%20is%20above%20the%20horizon%20for%2024%20continuous%20hours%20at%20least%20once%20per%20year%20(and%20therefore%20visible%20at%20solar%20midnight)%20and%20the%20centre%20of%20the%20Sun%20(ignoring%20refraction)%20is%20below%20the%20horizon%20for%2024%20continuous%20hours%20at%20least%20once%20per%20year%20(and%20therefore%20not%20visible%20at%20solar%20noon)) (65 [mj](#mj) − 250 [mj](#mj) = -185 [mj](#mj)) Circles, separate the five [geographical zones](https://en.wikipedia.org/wiki/Geographical_zone#:~:text=five%20main%20latitude%20regions) and depend on the [axial tilt](https://en.wikipedia.org/wiki/Axial_tilt#Earth:~:text=the%20angle%20between%20the%20ecliptic%20and%20the%20celestial%20equator%20on%20the%20celestial%20sphere) of the Earth🌏: 65 [₥](#mt).

#### 5 Dec time zones

Enable the [“Grid” toggle input](#toggles) above [Table 1](#tbl-map) to see Latitudes [-2](https://en.wikipedia.org/wiki/72nd_parallel_south#:~:text=a%20circle%20of%20latitude%20that%20is%2072%20degrees%20south%20of%20the%20Earth's%20equatorial%20plane%20in%20the%20Antarctic) (-200 [mj](#mj)), [-1](https://en.wikipedia.org/wiki/36th_parallel_south#:~:text=a%20circle%20of%20latitude%20that%20is%2036%20degrees%20south%20of%20the%20Earth's%20equatorial%20plane) (-100 [mj](#mj)), [0](https://en.wikipedia.org/wiki/Equator#:~:text=the%20circle%20of%20latitude%20that%20divides%20Earth%20into%20the%20Northern%20and%20Southern%20hemispheres) (0 [mj](#mj)), [1](https://en.wikipedia.org/wiki/36th_parallel_north#:~:text=a%20circle%20of%20latitude%20that%20is%2036%20degrees%20north%20of%20the%20Earth's%20equatorial%20plane) (100 [mj](#mj)), and [2](https://en.wikipedia.org/wiki/72nd_parallel_north#:~:text=a%20circle%20of%20latitude%20that%20is%2072%20degrees%20north%20of%20the%20Earth's%20equatorial%20plane%2C%20in%20the%20Arctic) (200 [mj](#mj)) on the [map](#fig-distmap) above along with the ten major lines of longitude that divide the Earth🌎into the ten Dec time zones. In Dec, [Longitude 0](https://en.wikipedia.org/wiki/18th_meridian_west#:~:text=a%20line%20of%20longitude%20that%20extends%20from%20the%20North%20Pole%20across%20the%20Arctic%20Ocean%2C%20Greenland%2C%20Iceland%2C%20the%20Atlantic%20Ocean%2C%20the%20Canary%20Islands%2C%20the%20Southern%20Ocean%2C%20and%20Antarctica%20to%20the%20South%20Pole) (0 [mw](#mw)) serves as the [Prime Meridian](https://en.wikipedia.org/wiki/Prime_meridian#:~:text=an%20arbitrarily%2Dchosen%20meridian%20%28a%20line%20of%20longitude%29%20in%20a%20geographic%20coordinate%20system%20at%20which%20longitude%20is%20defined%20to%20be%200%C2%B0), the [International Date Line](https://en.wikipedia.org/wiki/International_Date_Line#:~:text=the%20line%20between%20the%20South%20and%20North%20Poles%20that%20is%20the%20boundary%20between%20one%20calendar%20day%20and%20the%20next), the start of Zone 0, and the end of Zone 9.

Like the ten major lines of longitude that separate them, the ten Dec time zones are numbered 0 to 9. The [integer](https://en.wikipedia.org/wiki/Integer#:~:text=the%20number%20zero%20(0)%2C%20a%20positive%20natural%20number%20%281%2C%202%2C%203%2C%20...%29%2C%20or%20the%20negation%20of%20a%20positive%20natural%20number%20%28%E2%88%921%2C%20%E2%88%922%2C%20%E2%88%923%2C%20...%29) assigned to each time zone is its “time zone offset” ([tzo](#tzo)). Dec measures [tzo](#tzo) in single-digit, non-negative decidays ([d🝰](#dd)). The [deci](https://en.wikipedia.org/wiki/Deci-#:~:text=denoting%20a%20factor%20of%20one%20tenth) prefix means a tenth (10⁻¹). To find its corresponding [tzo](#tzo), we [floor](https://en.wikipedia.org/wiki/Floor_and_ceiling_functions#:~:text=the%20greatest%20integer%20less%20than%20or%20equal%20to%20x) the deciwěi ([dw](#dw)) longitude of a location: ⌊⌋ = .

Each Dec time zone is 0.1 [w](#w) wide and 0.5 [j](#j) long. While 1 [j](#j) is always about one (~1) [o](#o) long, the length of a [w](#w) [varies by latitude](https://en.wikipedia.org/wiki/Longitude#Length_of_a_degree_of_longitude:~:text=depends%20only%20on%20the%20radius%20of%20a%20circle%20of%20latitude). At the Equator, a [w](#w) is ~1 [o](#o) long. At the [North](https://en.wikipedia.org/wiki/North_Pole#:~:text=the%20point%20in%20the%20Northern%20Hemisphere%20where%20the%20Earth%27s%20axis%20of%20rotation%20meets%20its%20surface) (250 [mj](#mj)) or [South](https://en.wikipedia.org/wiki/South_Pole#:~:text=the%20point%20in%20the%20Southern%20Hemisphere%20where%20the%20Earth%27s%20axis%20of%20rotation%20meets%20its%20surface) (-250 [mj](#mj)) Pole, the length of a [w](#w) is zero. The approximate length in [o](#o) of a [w](#w) is the [cosine](https://en.wikipedia.org/wiki/Sine_and_cosine#:~:text=the%20ratio%20of%20the%20length%20of%20the%20adjacent%20leg%20to%20that%20of%20the%20hypotenuse) of its latitude, which Dec can calculate using turns, [radians](https://en.wikipedia.org/wiki/Radian#:~:text=the%20dimensionless%20unit%20of%20angle%20in%20the%20International%20System%20of%20Units), or [degrees](https://en.wikipedia.org/wiki/Degree_(angle)#:~:text=a%20unit%20of%20measurement%20of%20a%20plane%20angle%20in%20which%20one%20full%20rotation%20is%20assigned%20the%20value%20of%20360%20degrees): cos() = .

#### 6 Zone equatorial meter (zem)

[![](../asset/Modulor_measurements.svg)](../asset/Modulor_measurements.svg) [Wikimedia](https://commons.m.wikimedia.org/wiki/File:Modulor_measurements.svg#mw-jump-to-license)

Apart from [o](#o), Dec also measures distance using a unit called the **z**one **e**quatorial **m**eter (zem). An [o](#o) is a hundred million (10⁸) zem ([z](#z)). The width of a Dec time zone at the Equator is approximately ten million (~10⁷) [z](#z). Similarly, the distance from the Equator to one of the Poles is ~10⁷ [SI](#si) [meters](https://en.wikipedia.org/wiki/Metre#Definition:~:text=the%20base%20unit%20of%20length%20in%20the%20International%20System%20of%20Units) ([sim](#sim)). A decijīng ([dj](#dj)) is ~10⁷ [z](#z) long and a [quarter meridian](https://en.wikipedia.org/wiki/Meridian_arc#Full_meridian_%28polar_perimeter%29:~:text=The%20distance%20from%20the%20equator%20to%20the%20pole) is ~10⁷ [sim](#sim) long.

[![](../asset/hands.svg)](../asset/hands.svg) [Wikimedia](https://commons.wikimedia.org/wiki/File:Typing-colour_for-finger-positions.svg)

#### 7 Length area volume

You can approximate a [z](#z) using your hands🤲. With your palms flat on a table in front of you and the tips of your thumbs👍touching, the maximum distance between the tips of your pinkies is ~1 [z](#z). When you spread out the fingers on one hand✋, make the [ILY](https://en.wikipedia.org/wiki/ILY_sign#:~:text=a%20sign%20from%20a%20combination%20of%20the%20signs%20for%20the%20letters%20I%2C%20L%2C%20and%20Y%20%28for%20%22I%20love%20you%22%29)🤟sign, or the “[call me](https://en.wikipedia.org/wiki/Shaka_sign#:~:text=the%20gesture%20is%20commonly%20understood%20to%20mimic%20the%20handset%20of%20a%20traditional%20landline%20telephone)”, “[drink](https://en.wikipedia.org/wiki/Shaka_sign#:~:text=placing%20the%20thumb%20to%20the%20mouth%20and%20motioning%20the%20little%20finger%20upward%20as%20if%20tipping%20up%20a%20bottle%27s%20bottom%20end)”, or “[shaka](https://en.wikipedia.org/wiki/Shaka_sign#:~:text=a%20gesture%20with%20friendly%20intent%20often%20associated%20with%20Hawaii%20and%20surf%20culture)”🤙sign, your thumb and pinky tips are roughly 0.5 [z](#z) apart.

[![](../asset/squareZem.svg)](../asset/squareZem.svg) [Wikimedia](https://commons.wikimedia.org/wiki/File:Extended_arm.jpg)

To visualize a square zem ([z²](#z2)), imagine two people making a square with their forearms💪. Each of the two people creates a corner and two sides of the square by holding their right elbow with their left hand, like [John Wayne](https://en.wikipedia.org/wiki/John_Wayne#:~:text=Wayne%2C%20was-,an%20American%20actor,-.%20Nicknamed%20%22Duke) at the end of the 1956 film [The Searchers](https://en.wikipedia.org/wiki/The_Searchers#:~:text=a%201956%20American%20epic%20Western%20film), and then completes the square by placing their right hand on the right elbow of the other person.

[![](../asset/Big-John-holding-his-arm_scaled.png)](../asset/Big-John-holding-his-arm_scaled.png) [True West](https://www.truewestmagazine.com/article/the-searchers-2/#:~:text=he%20grabbed%20his%20right%20arm%20with%20his%20left%20hand%20at%20the%20elbow)

You can also imagine a [z²](#z2) to be a square pillow that fits in between your knees and feet🦶when you are sitting or lying on a couch🛋️or a bed🛏️ and extends from your knees to either your ankles or the soles of your feet. Each side of the imaginary pillow is 1 [z](#z), 4 [SI](#si) decimeters ([sidm](#sidm)), or 16 Dec inches long, which is probably about the width of your hips or shoulders.

[![](../asset/Man_Lifting_Barbell_Cartoon.svg)](../asset/Man_Lifting_Barbell_Cartoon.svg) [Wikimedia](https://commons.wikimedia.org/wiki/File:Man_Lifting_Barbell_Cartoon.svg)

#### 8 Typical seat height

According to [dimensions.com](https://www.dimensions.com), 115 [centizem](#cz) ([cz](#cz)) is the [typical seat height](https://www.dimensions.com/element/sitting-female-side-1#:~:text=Seat%20Height%20(Typical)%3A-,18%E2%80%9D%20%7C%2046%20cm,-Style%3A%20Casual) for both men and women in the age range of 25 to 45 [y](#y). The [centi](https://en.wikipedia.org/wiki/Centi-#:~:text=a%20factor%20of%20one%20hundredth) prefix means a hundredth (10⁻²). A box📦or [cube pouf](https://www.dimensions.com/element/cube-poufs#:~:text=simple%20forms%20great%20for%20sitting%2C%20foot%20rests%20or%20temporary%20side%20tables) that is the size of a cubic zem ([z³](#z3)) would likely fit under a typical chair or in between the shins of two people sitting in front of each other with their knees and feet 1 [z](#z) apart.

[![](../asset/cubicZem.svg)](../asset/cubicZem.svg) [Dimensions.com](https://www.dimensions.com/element/sitting-male-side-1)

#### 9 Perpetually setting sun

In [Slovak](https://sk.wikipedia.org/wiki/Zem)🇸🇰, [zem](#z) means Earth. This is fitting because all of the Dec units introduced above are derived from physical attributes of the Earth. At the Equator, the Earth rotates on its axis at a speed of about 1.00188 [v](#v). If we could maintain this speed while flying West in an airplane✈️towards the setting sun, we would be able to perpetually fly [into the sunset](https://tvtropes.org/pmwiki/pmwiki.php/Main/RidingIntoTheSunset)🌅.

#### 10 Airplane cruising speed

To travel fast enough for a perpetual sunset, we would need to [sustain](https://en.wikipedia.org/wiki/Supercruise#:~:text=sustained%20supersonic%20flight) [supersonic](https://en.wikipedia.org/wiki/Supersonic_speed#:~:text=the%20speed%20of%20an%20object%20that%20exceeds%20the%20speed%20of%20sound) flight. The [speed of sound](https://en.wikipedia.org/wiki/Speed_of_sound#:~:text=the%20distance%20travelled%20per%20unit%20of%20time%20by%20a%20sound%20wave)🔊([sos](#sos)) at 15 [degrees Celsius](https://en.wikipedia.org/wiki/Celsius#:~:text=the%20unit%20of%20temperature%20on%20the%20Celsius%20temperature%20scale) ([°C](#degc)) and 1 [standard atmosphere](https://en.wikipedia.org/wiki/Standard_atmosphere_(unit)#:~:text=a%20unit%20of%20pressure%20defined%20as%20101325%20Pa) is Mach 1 or approximately 735 [mv](#mv). [Mach numbers](https://en.wikipedia.org/wiki/Mach_number) are relative to the [sos](#sos), which varies greatly by air temperature. The approximate [cruising](https://en.wikipedia.org/wiki/Cruise_%28aeronautics%29#:~:text=phase%20of%20aircraft%20flight%20from%20when%20the%20aircraft%20levels%20off%20after%20a%20climb) speed of a [Boeing 747](https://en.wikipedia.org/wiki/Boeing_747#:~:text=sweep%2C%20allowing%20a-,Mach%C2%A00.85,-%28490%C2%A0kn;%20900) is 540 [mv](#mv) or Mach 0.85.

The highway🛣️speed of a car🚗is roughly tenfold slower than the cruising speed of an airplane. If we are driving on a highway at a speed of 50 [mv](#mv) and our exit is 1000 [z](#z) away, we have 20 lilidays ([l🝰](#ld)) until we have to exit the highway. The [lili](https://en.wikipedia.org/wiki/Numeral_prefix#Table_of_number_prefixes_in_English:~:text=or%0A105-,centimilli,-%E2%80%93) prefix means a hundred-thousandth (10⁻⁵). As we approach our exit, we can periodically check a countdown of the remaining [z](#z):

#### 11 Lilidays and beats

Dec refers to [l🝰](#ld) as beats ([b](#b)) because they last about as long as heart❤️beats or [musical beats](https://en.wikipedia.org/wiki/Beat_(music)#:~:text=I-,n%20music%20and%20music%20theory%2C%20the%20beat%20is%20the%20basic%20unit%20of%20time,-%2C%20the). In Dec, 1 [🝰](#d) can be split into 100 centidays ([c🝰](#cd)) or 100000 (10⁵) [b](#b) and 1 [mo](#mo) can be divided into 100 magnazem ([Mz](#Mz)) or 10⁵ [z](#z). The [magna](https://en.wiktionary.org/wiki/magnus#Adjective:~:text=literally%29%3A-,great%2C%20large%2C%20big,-%3B%20%28of) prefix means a thousand (10³). By changing prefixes and units, we can adapt [mv](#mv) for different [magnitudes](https://en.wikipedia.org/wiki/Magnitude_%28mathematics%29#:~:text=a%20property%20which%20determines%20whether%20the%20object%20is%20larger%20or%20smaller%20than%20other%20objects%20of%20the%20same%20kind): [mv](#mv) = [mo](#mo)/[🝰](#d) = [Mz](#Mz)/[c🝰](#cd) = [z](#z)/[b](#b).

#### 12 Marathon and lap

Since 1924, the distance of an Olympic marathon has been 1.054875 [mo](#mo). In Dec, a marathon is 1 [mo](#mo), as [originally defined](https://en.wikipedia.org/wiki/Marathon#Distance:~:text=Games%20were%20about-,40%20kilometres,-%2824.9%C2%A0mi) for the [first modern Olympic games](https://en.wikipedia.org/wiki/1896_Summer_Olympics#:~:text=the%20first%20international%20Olympic%20Games%20held%20in%20modern%20history) in 1896. The 2026 [world record marathon time](https://en.wikipedia.org/wiki/Marathon#Area_records:~:text=World-,1%3A59%3A30,2026,-Sabastian%20Sawe%C2%A0) is about 83 [m🝰](#md). If we ran 1 [mo](#mo) in 83 [m🝰](#md), our approximate mean speed would be 12.0482 [mv](#mv) and our approximate mean [slowness](https://en.wiktionary.org/wiki/slowness#Noun:~:text=the%20reciprocal%20of%20velocity%2C%20that%20delineates%20the%20amount%20of%20time%20required%20for%20an%20object%20to%20travel%20a%20given%20distance) would be 83 tar ([ʌ](#tar)).

Whereas an [mo](#mo) is a marathon, an [Mz](#Mz) is a [lap](https://en.wiktionary.org/wiki/lap#Noun_2:~:text=One%20circuit%20around%20a%20race%20track) around a standard [running track](https://en.wikipedia.org/wiki/Running_track#Measurement_of_a_track:~:text=running%20track%20is-,400%C2%A0m,-%281%2C312.3%C2%A0ft) using its [innermost lane](https://en.wikipedia.org/wiki/Running_track#Lane_measurement:~:text=Delta%20%28800m%29-,1,400.000%20m,-36.80%20m). Humans usually [transition from walking to running](https://en.wikipedia.org/wiki/Transition_from_walking_to_running#Preferred_transition_speed:~:text=typically%20occurs%20around-,2.0%C2%A0m/s,-%287.2%C2%A0km) at a speed of around 4.3 [mv](#mv). The approximate range of [preferred walking speeds](https://en.wikipedia.org/wiki/Preferred_walking_speed) for humans is [2.4](https://en.wikipedia.org/wiki/Preferred_walking_speed#:~:text=%C2%A0km/h%3B-,2.5%C2%A0mph,-%3B%203.6%C2%A0ft) to [3.6](https://en.wikipedia.org/wiki/Preferred_walking_speed#:~:text=%C2%A0km/h%3B-,3.7%C2%A0mph,-%3B%205.4%C2%A0ft) [mv](#mv). A walking speed of 3 [mv](#mv) = 300 [z](#z)/[m🝰](#md) and a [step length](https://en.wikipedia.org/wiki/Effect_of_gait_parameters_on_energetic_cost#Step_Length:~:text=a%20measure%20of%20the%20distance%2C%20parallel%20to%20the%20direction%20of%20travel%2C%20between%20the%20initial%20point%20of%20contact%20of%20one%20foot%20and%20the%20successive%20initial%20point%20of%20contact%20of%20the%20opposite%20foot) of 2 [z](#z) correspond to a [cadence](https://en.wikipedia.org/wiki/Gait_%28human%29#:~:text=rate%20at%20which%20someone%20walks%20that%20is%20measured%20in%20steps%20per%20minute) of 150 steps per [m🝰](#md).

#### 13 Speed and slowness

$$\textsf{ʌ} = \textsf{v}^{\text{-1}} = \dfrac{1}{\textsf{v}} = \dfrac{\mathbf{🝰}}{\textsf{o}} = \dfrac{\textsf{m}\mathbf{🝰}}{\textsf{mo}} = \dfrac{\textsf{b}}{\textsf{Mz}} \tag{1}$$

In [Equation 1](#eq-v) above, [ʌ](#tar) is the inverse of [v](#v) and is equivalent to [🝰](#d) per [o](#o), [m🝰](#md) per [mo](#mo), or [b](#b) per [Mz](#Mz). To summarize world records in running, we can either divide a distance by a time to get a mean speed, such as [1000](https://en.wikipedia.org/wiki/400_metres#:~:text=a%20sprint%20event%20in%20track%20and%20field%20competitions) [z](#z) / 50 [b](#b) = 20 [mv](#mv) and [4000](https://en.wikipedia.org/wiki/1600_meters#:~:text=a%20middle%20distance%20track%20and%20field%20running%20event) [z](#z) / 256 [b](#b) = 15.625 [mv](#mv), or divide a time by a distance to get a mean slowness, like 50 [b](#b) / [1](https://en.wikipedia.org/wiki/400_metres#:~:text=a%20sprint%20event%20in%20track%20and%20field%20competitions) [Mz](#Mz) = 50 [ʌ](#tar) and 256 [b](#b) / [4](https://en.wikipedia.org/wiki/1600_meters#:~:text=a%20middle%20distance%20track%20and%20field%20running%20event) [Mz](#Mz) = 64 [ʌ](#tar).

#### 14 Gravity and acceleration

Near the surface of the Earth, [gravity](https://en.wikipedia.org/wiki/Gravity_of_Earth) speeds up a falling object by about 18.3 [mv](#mv) every [b](#b) ([mv](#mv)/[b](#b)). Dec rounds [standard gravity](https://en.wikipedia.org/wiki/Standard_gravity) to 18.3 [mv](#mv)/[b](#b) ([z](#z)/[b](#b)²) to define a unit of [acceleration](https://en.wikipedia.org/wiki/Acceleration) called the grav, which is short for *gravitās*, the Latin word for heaviness. The symbol for grav can be [🜃](#grav) or capital G. Like the [o](#o), [v](#v), [y](#y), and [🝰](#d), the [🜃](#grav) is based on a physical property of the Earth.

A car🚗can speed up from 0 to 60 [mv](#mv) in 10 [b](#b) by accelerating at 6 [mv](#mv)/[b](#b) or roughly 1/3 [🜃](#grav). [Roller coaster](https://en.wikipedia.org/wiki/Roller_coaster)🎢riders can feel up to about 5 [🜃](#grav) and [fighter pilots](https://en.wikipedia.org/wiki/G-suit) wearing [g-suits](https://en.wikipedia.org/wiki/G-suit#:~:text=a%20flight%20suit%20worn%20by%20aviators%20and%20astronauts%20who%20are%20subject%20to%20high%20levels%20of%20acceleration%20force) can withstand approximately 9 [🜃](#grav). Dec measures [jerk](https://en.wikipedia.org/wiki/Jerk_%28physics%29#:~:text=acceleration%20over%20time) in a unit called grav a beat ([Gab](#Gab)), which is 1 [🜃](#grav)/[b](#b) or 18.3 [z](#z)×[p](#p)³. Every [elevator](https://en.wikipedia.org/wiki/Elevator) should keep its jerk below about 0.2 [Gab](#Gab) to ensure a smooth ride.

#### 15 Heart rate tempo

Equations [2](#eq-q), [3](#eq-kq), and [4](#eq-p) below show that a [quotidie](https://en.wiktionary.org/wiki/quotidie#:~:text=at%20his%20house-,every%20day,-.) ([q](#q)) is once per [🝰](#d), a magnaquotidie ([Mq](#Mq)) is once per [m🝰](#md) or 10³ [q](#q), and a perbeat ([p](#p)) is [b](#b)⁻¹, once per [b](#b), 100 [Mq](#Mq), or a hundred thousand (10⁵) [q](#q). A [normal resting heart rate](https://en.wikipedia.org/wiki/Heart_rate#:~:text=heart%20rate%20is-,60%E2%80%93100%20bpm,-.%20An%20ultra%2Dtrained) is between 86.4 and 144 [Mq](#Mq). The 1976 song “[Turn the beat around](https://en.wikipedia.org/wiki/Turn_the_Beat_Around#:~:text=a%20disco%20song%20written%20by%20Gerald%20Jackson%20and%20Peter%20Jackson%2C%20and%20performed%20by%20American%20actress%20and%20singer%20Vicki%20Sue%20Robinson%20in%201976)”, which is the unofficial anthem of Dec, has an approximate [tempo](https://en.wikipedia.org/wiki/Tempo#:~:text=pace%20of%20a%20given%20composition) of 186 [Mq](#Mq).

$$\textsf{q} = \dfrac{1}{\style{position:relative;top:-0.3em;}{\mathbf{🝰}}} \tag{2}$$

$$\textsf{Mq} = \dfrac{1}{\style{position:relative;top:-0.3em;}{\text{m}\mathbf{🝰}}} = \dfrac{1000}{\style{position:relative;top:-0.3em;}{\mathbf{🝰}}} \tag{3}$$

$$\textsf{p} = \textsf{b}^{\text{-}1} = \dfrac{1}{\textsf{b}} = \dfrac{100}{\style{position:relative;top:-0.3em;}{\text{m}\mathbf{🝰}}} = \dfrac{10^5}{\style{position:relative;top:-0.3em;}{\mathbf{🝰}}} \tag{4}$$

#### 16 Frequency period wavelength

Dec uses [q](#q), [b](#b), and [z](#z), often with unit prefixes, to measure the [frequency](https://en.wikipedia.org/wiki/Frequency#:~:text=the%20number%20of%20occurrences%20of%20a%20repeating%20event%20per%20unit%20of%20time), [period](https://en.wikipedia.org/wiki/Frequency#:~:text=the%20reciprocal%20of%20the%20frequency), and [wavelength](https://en.wikipedia.org/wiki/Wavelength#:~:text=the%20distance%20over%20which%20the%20wave%27s%20shape%20repeats), respectively, of a sound or light wave. Equations [5](#eq-freq), [6](#eq-peri), and [7](#eq-wave) below show how frequency, period, and wavelength are related to each other and to speed. The speed of light ([sol](#sol)) is 64755170928 [Mz](#Mz) per [🝰](#d), which is approximately 880965 times faster than the [sos](#sos).

$$\text{frequency} = \dfrac{\text{speed}}{\text{wavelength}} = \dfrac{1}{\text{period}} \tag{5}$$

$$\text{period} = \dfrac{\text{wavelength}}{\text{speed}} = \dfrac{1}{\text{frequency}} \tag{6}$$

$$\text{wavelength} = \text{speed} \times \text{period} = \dfrac{\text{speed}}{\text{frequency}} \tag{7}$$

#### 17 Visible audible frequencies

The approximate frequency limits of human senses are 328.32 to 682.56 trillion [p](#p) for [visible](https://en.wikipedia.org/wiki/Visible_spectrum#:~:text=the%20band%20of%20the%20electromagnetic%20spectrum%20that%20is%20visible%20to%20the%20human%20eye) light and [17.28](https://en.wikipedia.org/wiki/Hearing_range#:~:text=commonly%20given%20as%2020%20to%2020%2C000) to [17280](https://en.wikipedia.org/wiki/Hearing_range#:~:text=commonly%20given%20as%2020%20to%2020%2C000) [p](#p) for [audible](https://en.wikipedia.org/wiki/Hearing_range#:~:text=the%20frequency%20range%20that%20can%20be%20heard%20by%20humans) sound. The range inputs below control the sound player beneath them. The first range input below represents a frequency of [p](#p), a period of 1 / [p](#p) = milibeats ([mb](#mb)), and a wavelength of 735.048 [mv](#mv) / [p](#p) = [z](#z).

#### 18 Octave and note

In addition to [p](#p), we can also express frequencies in [octaves](https://en.wikipedia.org/wiki/Octave#:~:text=an%20interval%20between%20two%20notes%2C%20one%20having%20twice%20the%20frequency%20of%20vibration%20of%20the%20other) ([ꭓ](#chroma)), which are twofold changes (doublings) in frequency, or decioctaves ([dꭓ](#dchroma)), which are tenths of a [ꭓ](#chroma). The approximate frequency limits are 3 to 103 [dꭓ](#dchroma) for human hearing and 23.76 to 3616.64 [p](#p) or 8 to 80 [dꭓ](#dchroma) for an 88-key piano🎹. Equations [8](#eq-octa) and [9](#eq-perb) and the [source code](https://en.wikipedia.org/wiki/Source_code#:~:text=human%20readable%20plain%20text%20that%20eventually%20results%20in%20controlling%20the%20behavior%20of%20a%20computer) below convert between [ꭓ](#chroma) and [p](#p).

$$\text{ꭓ} = \log_2\!\left(\frac{\text{p}}{14.1275}\right) \tag{8}$$

$$\text{p} = 14.1275 \times 2^{\text{ꭓ}} \tag{9}$$

## Julia

``` julia
lakhaq(x) = 14.1275 * 2.0^x
```

    lakhaq (generic function with 1 method)

``` julia
octave(p) = log2(p / 14.1275)
```

    octave (generic function with 1 method)

``` julia
octave(113.02)
```

    3.0

``` julia
lakhaq(3)
```

    113.02

## Observable JavaScript

``` js
lakhaq = x => 14.1275 * 2 ** x;
octave = p => Math.log2(p / 14.1275);
octave(113.02)
```

``` js
lakhaq(3)
```

## Python

``` python
from math import log2
lakhaq = lambda x: 14.1275 * 2 ** x
octave = lambda p: log2(p / 14.1275)
octave(113.02)
```

    3.0

``` python
lakhaq(3)
```

    113.02

## R

``` downlit
lakhaq <- \(x) 14.1275 * 2^x
octave <- \(p) log2(p / 14.1275)
octave(113.02)
```

    [1] 3

``` downlit
lakhaq(3)
```

    [1] 113.02

#### 19 Color and sound

Each [dꭓ](#dchroma) has a corresponding musical note that determines its Decolor label. The idea of linking colors and musical notes dates back to the 1704 book by [Isaac Newton](https://en.wikipedia.org/wiki/Isaac_Newton#:~:text=an%20English%20polymath) entitled [Opticks](https://en.wikipedia.org/wiki/Opticks#:~:text=a%20collection%20of%20three%20books%20by%20Isaac%20Newton)[^1]. On 2025+080, I read [The Color of Sound](https://www.flutopedia.com/sound_color.htm) by [Clint Goss](https://www.clintgoss.com)[^2], which presents a mathematical method of associating musical notes with colors by matching sound and light frequencies.

The lollipops🍭in the chart below represent the ten Dec notes in Octave 4. The lollipops and the [dꭓ](#dchroma) values above them are labeled with the ten main Decolors. Beneath each lollipop is its frequency rounded to the nearest [p](#p). Click a lollipop to hear its associated Dec [chime](https://en.wikipedia.org/wiki/Chime#:~:text=the%20sounds%20produced%20by%20a%20striking%20clock%20to%20announce%20the%20hours) (Dechime). The chart demonstrates that data points can be labeled with both color and sound.

The name “Dechime” comes from [striking clocks](https://en.wikipedia.org/wiki/Striking_clock#:~:text=play%20sequences%20of%20chimes%20on%20the%20quarter%2Dhours), which can play melodies called [clock chimes](https://en.wikipedia.org/wiki/Clock_chime#:~:text=melodies%20played%20at%20intervals%20upon%20a%20set%20of%20bells%20to%20mark%20the%20passage%20of%20time). In the highway exit countdown example above, Dechimes could in increments of 100 [z](#z), starting with Note 9 when 900 [z](#z) remain and ending with Note 0 when 0 [z](#z) are left. Listening to countdowns instead of looking at them allows drivers to keep their eyes on the road.

#### 20 Multiples and submultiples

We can measure period in [b](#b) or [🝰](#d), length in [o](#o) or [z](#z), and frequency in [q](#q). Whereas [o](#o) and [🝰](#d) are turns ([t](#t)), [b](#b) and [z](#z) are [t](#t) [submultiples](https://en.wikipedia.org/wiki/Multiple_%28mathematics%29#:~:text=of%20%22a%20being-,a%20unit%20fraction,-of%20b%22%20%28a), [q](#q) are inverse turns ([ꊰ](#f)), and [p](#p) are inverse turn multiples. The symbol for inverse turns can either be the [Yi syllable](https://en.wikipedia.org/wiki/Yi_Syllables#Syllables:~:text=the%20Liangshan%20Standard%20Yi%20script%20for%20writing%20the%20Nuosu%20%28or%20Northern%20Yi%2C%20Sichuan%20Yi%29%20language) [ꊰ](#f) or the letter [f](#f). [Equation 10](#eq-f) below converts [t](#t) to [ꊰ](#f), but could instead turn [ꊰ](#f) into [t](#t) if [ꊰ](#f) and [t](#t) swapped places: [t](#t) = [ꊰ](#f)⁻¹ = 1/[ꊰ](#f).

$${\large\textsf{ꊰ}} = \textsf{t}^{\text{-1}} = \dfrac{1}{\textsf{t}} \tag{10}$$

[Table 3](#tbl-sub) below lists the names, prefixes, symbols, and [ꊰ](#f) values of [t](#t) submultiples. Outside of Dec, [hours](https://en.wikipedia.org/wiki/Hour#:~:text=contemporarily%20as%20exactly-,3%2C600%20seconds,-.%20There%20are%2060), [minutes](https://en.wikipedia.org/wiki/Minute#:~:text=a%20unit%20of%20time%20defined%20as%20equal%20to%2060%20seconds) (min), and [seconds](https://en.wikipedia.org/wiki/Second#:~:text=a%20unit%20of%20time%20derived%20from%20the%20division%20of%20the%20day) (sec) are used to measure both angles and time. Dec extends this flexibility to other units and beyond angles and time. For example, an [mb](#mb) and a [z](#z) can represent the same angle, distance, duration, length, orientation, and position.

| name | prefix | symbol | [ꊰ](#f) |
|----|----|----|---:|
| [dec](https://en.wikipedia.org/wiki/Deci-#:~:text=denoting%20a%20factor%20of%20one%20tenth) | deci | [đ](#dt) | 10¹ |
| [cent](https://en.wikipedia.org/wiki/Centi-#:~:text=a%20factor%20of%20one%20hundredth) | centi | [ȼ](#ct) | 10² |
| [mil](https://en.wikipedia.org/wiki/Milli-#:~:text=a%20factor%20of%20one%20thousandth) | mili | [₥](#mt) | 10³ |
| [alp](https://en.wiktionary.org/wiki/%E0%A4%85%E0%A4%B2%E0%A5%8D%E0%A4%AA#Sanskrit) | alpi | [ⱥ](#a) | 10⁴ |
| [lil](https://en.wiktionary.org/wiki/lilliputian#:~:text=A-,very%20small,-person%20or%20being) | lili | [ł](#l) | 10⁵ |
| [hauh](https://en.wikipedia.org/wiki/Heh_%28god%29#:~:text=his%20female%20counterpart%20%E1%B8%A4au%E1%B8%A5et) | hauhi | [ħ](#ht) | 10⁶ |
| [kauk](https://en.wikipedia.org/wiki/Kek_%28mythology%29#:~:text=Kek%27s%20female%20counterpart) | kauki | [ꝁ](#kt) | 10⁷ |
| [zem](https://en.wikipedia.org/wiki/History_of_the_metre#:~:text=one%20ten%2Dmillionth%20of%20the%20Earth%20quadrant) | zemi | [ƶ](#z) | 10⁸ |
| [nan](https://en.wikipedia.org/wiki/Nano-#:~:text=unit%20prefix%20meaning-,one%20billionth,-.%20Used%20primarily%20with) | nani | [ꞥ](#nt) | 10⁹ |

Table 3

The names and symbols in [Table 3](#tbl-sub) can replace those of more specific units. For example, **mil** ([₥](#mt)) is short for **mil**iturn and can stand for **mil**iwěi, **mil**ijīng, **mil**iroses, **mil**iorth, **mil**idays, or **mil**ivel, but not [**mil**ibeats](#mb), because a [beat](#b) is a turn submultiple and not a turn. More specifically, a [beat](#b) is a type of liliturn and therefore can be referred to as a [lil](https://en.wiktionary.org/wiki/lilliputian#:~:text=A-,very%20small,-person%20or%20being) ([ł](#l)).

Likewise, [dec](https://en.wikipedia.org/wiki/Deci-#:~:text=denoting%20a%20factor%20of%20one%20tenth) ([đ](#dt)) is short for [deci](https://en.wikipedia.org/wiki/Deci-#:~:text=denoting%20a%20factor%20of%20one%20tenth)turn and [cent](https://en.wikipedia.org/wiki/Centi-#:~:text=a%20unit%20prefix%20in%20the%20metric%20system%20denoting%20a%20factor%20of%20one%20hundredth) ([ȼ](#ct)) is an abbreviation of [centi](https://en.wikipedia.org/wiki/Centi-#:~:text=a%20unit%20prefix%20in%20the%20metric%20system%20denoting%20a%20factor%20of%20one%20hundredth)turn. In Dec, it is easy to convert [dec](https://en.wikipedia.org/wiki/Deci-#:~:text=denoting%20a%20factor%20of%20one%20tenth) to [hours](#h) ([🝮̵](#h)): 1 [đ](#dt) = 2.5 [🝮̵](#h), [hours](#h) to [cent](#ct), [mil](#mt), or [min](#m) ([′̵](#m)): 1 [🝮̵](#h) = 4 [ȼ](#ct) = 40 [₥](#mt) = 60 [′̵](#m), [cent](#ct) to [hours](#h), [mil](#mt), or [min](#m): 1 [ȼ](#ct) = [0.25](https://en.wiktionary.org/wiki/quarter-hour#:~:text=quarter%20of%20an%20hour%3B%20period%20of%20time%20equal%20to%2015%20minutes) [🝮̵](#h) = 15 [′̵](#m) = 10 [₥](#mt), [mil](#mt) to [min](#m), sec ([ꟍ](#s)), or lil: 1 [₥](#mt) = 1.5 [′̵](#m) = 90 [ꟍ](#s) = 100 [ł](#l), min to sec: 1 [′̵](#m) = 60 [ꟍ](#s), and sec to lil: 1 [ꟍ](#s) = 10/9 [ł](#l).

##### Hour minute second

Changing the [tzo](#tzo) using the “Zone” range input below only affects the [đ](#dt) digit of a Dec “time of day” ([to🝰](#tod)) that is expressed in [🝰](#d): 0., [ł](#l): , or [₥](#mt): . This remains true if the [to🝰](#tod) is converted to [₥](#mt) and [ꟍ](#s): , but not if it is transformed into an “hour minute second” ([🝮̵](#h)[′̵](#m)[ꟍ](#s)) triplet: . To convert to [t](#t), we divide a [t](#t) submultiple by its [ꊰ](#f) value.

##### Turn multiples

[Table 4](#tbl-mul) below shows the names, prefixes, symbols, and [t](#t) values of [t](#t) [multiples](https://en.wikipedia.org/wiki/Multiple_%28mathematics%29#:~:text=the%20product%20of%20any%20quantity%20and%20an%20integer). Tables [3](#tbl-sub) and [4](#tbl-mul) are like [mirror images](https://en.wikipedia.org/wiki/Mirror_image#:~:text=a%20reflected%20duplication%20of%20an%20object%20that%20appears%20almost%20identical). Dec uses lowercase letters for submultiples and uppercase letters for multiples. The nine lowercase letters in [Table 3](#tbl-sub) and the nine uppercase letters in [Table 4](#tbl-mul) form nine “multiplicative inverse pairs” ([mip](#mip)) such as dek ([Đ](#Dt)) and [đ](#dt) or cott ([Ȼ](#Ct)) and [ȼ](#ct).

| name | prefix | symbol | [t](#t) |
|----|----|----|---:|
| [dek](https://en.wikipedia.org/wiki/Deca-#:~:text=denoting%20a%20factor%20of%20ten) | deka | [Đ](#Dt) | 10¹ |
| [cott](https://en.wikipedia.org/wiki/Hecatoncheires#:~:text=Cottus) | cotta | [Ȼ](#Ct) | 10² |
| [magn](https://en.wiktionary.org/wiki/magnus#Latin:~:text=great) | magna | [M̸](#Mt) | 10³ |
| [ayut](https://en.wikipedia.org/wiki/Numeral_prefix#Table_of_number_prefixes_in_English:~:text=64%5D%0Adecakiskhiliosto%2D-,ayuta,-%E2%80%93) | ayuta | [Ⱥ](#At) | 10⁴ |
| [lakh](https://en.wikipedia.org/wiki/Lakh#:~:text=equal%20to%20one%20hundred%20thousand) | lakha | [Ł](#Lt) | 10⁵ |
| [heh](https://en.wikipedia.org/wiki/Heh_%28god%29#:~:text=the%20personification%20of%20infinity%20or%20eternity) | heha | [Ħ](#Ht) | 10⁶ |
| [kek](https://en.wikipedia.org/wiki/Kek_%28mythology%29#:~:text=the%20deification%20of%20the%20concept%20of%20primordial%20darkness) | keka | [Ꝁ](#Kt) | 10⁷ |
| [zen](https://en.wikipedia.org/wiki/Zenzizenzizenzic#:~:text=the%20eighth%20power%20of%20a%20number) | zena | [Ƶ](#Zt) | 10⁸ |
| [non](https://en.wiktionary.org/wiki/nonus#Latin:~:text=numeral-,ninth) | nona | [Ꞥ](#Nt) | 10⁹ |

Table 4

#### 21 Astronomical distance units

The [astronomical unit](https://en.wikipedia.org/wiki/Astronomical_unit#:~:text=length%20defined%20as-,149597870700%C2%A0m,-.%5B1) ([au](#au)) represents the average distance between the Sun and the Earth and is defined by Dec to be 3.74 magnaorth ([Mo](#Mo)). For astronomy, Dec defines a new unit called a “parallax hauhet” ([parhau](#parhau)) as 3.74 nonaorth ([No](#No)) divided by [𝜏](#2pi). The prefix nona means one billion (10⁹), [𝜏](#2pi) is the number of radians in a turn, and 1 [parhau](#parhau) is about 0.59524 [No](#No).

[![Unit circle marked in degrees and radians, with each key angle labeled as a fraction of pi, of tau, and of a turn, the signs of the six trigonometric functions in each quadrant, and corner diagrams for converting between turns, radians, and degrees.](../asset/Degree-Radian_Conversion_tau.svg)](../asset/Degree-Radian_Conversion_tau.svg) [![Unit circle marked in degrees and radians, with each key angle labeled as a fraction of pi, of tau, and of a turn, the signs of the six trigonometric functions in each quadrant, and corner diagrams for converting between turns, radians, and degrees.](../asset/Degree-Radian_Conversion_tau_dark.svg)](../asset/Degree-Radian_Conversion_tau_dark.svg) [Wikimedia](https://commons.wikimedia.org/wiki/File:Degree-Radian_Conversion_tau.svg)

#### 22 Light travel time

A light year ([ly](#ly)) is the [sol](#sol) multiplied by 365.25 days: 64755170928 [Mz](#Mz) / [🝰](#d) × 365.25 [🝰](#d) = 23651826181452 [Mz](#Mz). To convert a [parhau](#parhau) into [ly](#ly), we divide 3.74 [No](#No) by [𝜏](#2pi) and by the number of [No](#No) in 1 [ly](#ly): 3.74 / [𝜏](#2pi) / 0.23651826181452 ≈ 2.51667 [ly](#ly). A light beat is 6.4755170928 [o](#o), which means light can go around the world almost six and a half times in one [b](#b).

The average distance between the Earth and the Moon🌕is about 9.6 [o](#o). Light would need roughly 3 [b](#b) to go from the Earth to the Moon and back or nearly 3 [m🝰](#md) for the shortest possible round trip between Earth and Venus. The approximate distance from Earth to [Proxima Centauri b](https://en.wikipedia.org/wiki/Proxima_Centauri_b#:~:text=an%20exoplanet%20orbiting%20within%20the%20habitable%20zone%20of%20the%20red%20dwarf%20star%20Proxima%20Centauri%20in%20the%20constellation%20Centaurus), the nearest potentially [habitable](https://en.wikipedia.org/wiki/Planetary_habitability#:~:text=potential%20to%20develop%20and%20sustain%20an%20environment%20hospitable%20to%20life) [exoplanet](https://en.wikipedia.org/wiki/Exoplanet#:~:text=a%20planet%20outside%20the%20Solar%20System), is 1 [No](#No), 1.69 [parhau](#parhau), or 4.25 [ly](#ly).

#### 23 Diameter and distance

The [apparent diameter](https://en.wikipedia.org/wiki/Angular_diameter#:~:text=how%20large%20a%20sphere%20or%20a%20circle%20appears) of an object is how wide it appears. In turns, the apparent diameter is the actual diameter divided by the product of [𝜏](#2pi) and distance, as shown in [Equation 11](#eq-angdiam). Viewed from Earth, the Sun and the Moon both appear to be about 1.5 [₥](#mt) wide because the Sun is roughly 400 times wider but also around 400 times farther away than the Moon.

$$\text{apparent diameter} \approx \dfrac{\text{diameter}}{\tau \times \text{distance}} \tag{11}$$

The image below is based on the 2011 article entitled “Circle drawing as evaluative movement task in stroke rehabilitation: an explorative study” ([Krabben et al. 2011+023](#ref-krabben2011circle)) and is an overhead depiction of a person with their right arm extended in front of them and the tip of the middle finger of their right hand about 200 [cz](#cz) ahead of their right shoulder joint.

[![Overhead view of a person with the right arm stretched straight ahead, on axes in centizem; the shoulder is at 0 and the middle fingertip reaches about 200 centizem.](../asset/human_axes.png)](../asset/human_axes.png) [![Overhead view of a person with the right arm stretched straight ahead, on axes in centizem; the shoulder is at 0 and the middle fingertip reaches about 200 centizem.](../asset/human_axes_dark.png)](../asset/human_axes_dark.png)

In the image, the eyes are around 40 [cz](#cz) in front of the shoulder joints and therefore the tip of the middle finger of the right hand is roughly 160 [cz](#cz) ahead of the eyes. Each finger of the right hand represents an [arc length](https://en.wikipedia.org/wiki/Arc_length#:~:text=the%20length%20of%20a%20curve%20from%20beginning%20to%20end) of 10 [cz](#cz) and an angle of 1 [ȼ](#ct). With 20 hands, we could make a circle with an approximate radius of 160 [cz](#cz) and a circumference of about 1000 [cz](#cz).

Plugging 1 [cz](#cz) as the actual diameter and 160 [cz](#cz) as the distance into [Equation 11](#eq-angdiam) gives us an approximate apparent diameter of 1 [₥](#mt) ≈ 1 [cz](#cz) / [𝜏](#2pi) / 160 [cz](#cz). At a distance of 160 [cz](#cz), the approximate actual and apparent diameters are 5 [cz](#cz) and 5 [₥](#mt) for the width of one finger, 25 [cz](#cz) and 25 [₥](#mt) for one fist, and 50 [cz](#cz) and 50 [₥](#mt) for one hand with its fingers spread out.

[![](../asset/Measurements_of_the_hand.svg)](../asset/Measurements_of_the_hand.svg) [Wikimedia](https://commons.wikimedia.org/wiki/File:Measurements_of_the_hand.svg)

#### 24 Système international d’unités

As a scientist of European origin, I have a strong preference for the [International System of Units](https://en.wikipedia.org/wiki/International_System_of_Units#:~:text=the%20world%27s%20most%20widely%20used%20system%20of%20measurement) ([SI](#si)) over the United States🇺🇸([US](#us)) [customary measurement system](https://en.wikipedia.org/wiki/Imperial_and_US_customary_measurement_systems). Nevertheless, having grown up in the [US](#us), I understand the animosity towards unfamiliar measurement units expressed by Grandpa Simpson in “A Star Is Burns”, Season 6 Episode 18 of [The Simpsons](https://en.wikipedia.org/wiki/The_Simpsons#:~:text=an%20American%20animated%20sitcom).

[![Grandpa Simpson shaking his fist, captioned: The metric system is the tool of the devil! My car gets forty rods to the hoghead and that's the way I likes it!](../asset/metric.jpg)](../asset/metric.jpg)

#### 25 US customary units

Dec redefines [US](#us) customary units to facilitate their [conversion](https://en.wikipedia.org/wiki/Conversion_of_units#:~:text=the%20conversion%20of%20the%20unit%20of%20measurement%20in%20which%20a%20quantity%20is%20expressed) to and from [SI](#si) or Dec units. The values in the first column of the tables below are approximate [fold changes](https://en.wikipedia.org/wiki/Fold_change#:~:text=measure%20describing%20how%20much%20a%20quantity%20changes%20between%20an%20original%20and%20a%20subsequent%20measurement) from original to redefined [US](#us) customary units. A fold change of 1 means 0 [change](https://en.wikipedia.org/wiki/Relative_change#:~:text=compare%20two%20quantities%20while%20taking%20into%20account%20the%20%22sizes%22%20of%20the%20things%20being%20compared) is required for alignment with the Dec and [SI](#si) units displayed in the second and third columns, respectively.

Unlike Dec and [SI](#si), the [US](#us) customary measurement system does not use unit prefixes to scale units by [powers of ten](https://en.wikipedia.org/wiki/Power_of_10#:~:text=any%20of%20the%20integer%20powers%20of%20the%20number%20ten). Redefined [US](#us) customary units can serve as convenient reference points and provide intuitive names for certain multiples and submultiples of Dec and [SI](#si) units. For example, after being redefined, one hand is equal to 1 [sidm](#sidm) or 0.25 [z](#z).

#### 26 Length and distance

The [unidimensional](https://en.wiktionary.org/wiki/unidimensional#:~:text=not%20comparable%29-,one%2Ddimensional,-quotations%C2%A0%E2%96%BC) (1D) [US](#us) customary units in [Table 5](#tbl-1d) below can be split into two groups: [human-](https://en.wikipedia.org/wiki/List_of_human-based_units_of_measurement#:~:text=units%20of%20measurement%20based%20on%20human%20body%20parts) or horse-based length units and [surveying](https://en.wikipedia.org/wiki/Surveying#:~:text=determining%20the%20terrestrial%20positions%20of%20points%20based%20on%20the%20distances%20and%20angles%20between%20them) distance units. A horse🐴length is about as long as a [cruiser](https://en.wikipedia.org/wiki/Cruiser_%28motorcycle%29#:~:text=a%20motorcycle%20in%20the%20style%20of%20those%20made%20by%20American%20manufacturers) or [touring motorcycle](https://en.wikipedia.org/wiki/Touring_motorcycle#:~:text=a%20type%20of%20motorcycle%20designed%20for%20touring)🏍️, as long as the [tallest National Basketball🏀Association players](https://en.wikipedia.org/wiki/List_of_tallest_players_in_NBA_history#List) are tall, and roughly half of the length of a [compact](https://en.wikipedia.org/wiki/Compact_car#:~:text=sits%20between%20subcompact%20cars%20and%20mid%2Dsize%20cars) to [mid-size](https://en.wikipedia.org/wiki/Mid-size_car#:~:text=larger%20than%20compact%20cars%20and%20smaller%20than%20full%2Dsize%20cars) car.

| [US](#us) 1D unit | [zem](#z) | [sim](#sim) |
|----|----|----|
| 0.9843 [inches](https://en.wikipedia.org/wiki/Inch) | 0.0625 | 0.025 |
| 0.9843 [palms](https://en.wikipedia.org/wiki/Palm_(unit)) | 0.1875 | 0.075 |
| 0.9843 [hands](https://en.wikipedia.org/wiki/Hand_(unit)) | 0.25 | 0.1 |
| 0.9843 [shaftments](https://en.wikipedia.org/wiki/Shaftment) | 0.375 | 0.15 |
| 0.9942 [links](https://en.wikipedia.org/wiki/Link_(unit)) | 0.5 | 0.2 |
| 0.9843 [spans](https://en.wikipedia.org/wiki/Span_(unit)) | 0.5625 | 0.225 |
| 0.9843 [feet](https://en.wikipedia.org/wiki/Foot_(unit)) | 0.75 | 0.3 |
| 0.9843 [yards](https://en.wikipedia.org/wiki/Yard) | 2.25 | 0.9 |
| 0.9843 [fathoms](https://en.wikipedia.org/wiki/Fathom) | 4.5 | 1.8 |
| 0.9843 [horse length](https://en.wikipedia.org/wiki/Horse_length) | 6 | 2.4 |
| 0.9942 [rods](https://en.wikipedia.org/wiki/Rod_(unit)) | 12.5 | 5 |
| 0.9942 [chains](https://en.wikipedia.org/wiki/Chain_(unit)) | 50 | 20 |
| 0.9942 [furlongs](https://en.wikipedia.org/wiki/Furlong) | 500 | 200 |
| 0.9942 [miles](https://en.wikipedia.org/wiki/Mile) | 4000 | 1600 |
| 0.9942 [leagues](https://en.wikipedia.org/wiki/League_(unit)) | 12000 | 4800 |

Table 5

#### 27 Miles per hour

In Dec, a mile per [🝮](#h) (m/🝮) is exactly 1 [mv](#mv), 1.6 [SI](#si) kilometers per [🝮](#h) ([sikm/🝮](#kmph)), 1 hauhiorth ([ho](#ho)) per [m🝰](#md), 1 naniorth ([no](#no)) per hauhiday ([h🝰](#hd)), or 1 [cubit](https://en.wikipedia.org/wiki/Cubit#:~:text=an%20ancient%20unit%20of%20length%20based%20on%20the%20distance%20from%20the%20elbow%20to%20the%20tip%20of%20the%20middle%20finger) ([𓂣](#ell)) per [s](#s): [mv](#mv) = [ho](#ho)/[m🝰](#md) = [no](#no)/[h🝰](#hd) = [𓂣](#ell)/[s](#s), where a [ho](#ho) is a cottazem ([Cz](#Cz)), a [no](#no) is a decizem ([dz](#dz)), and a [𓂣](#ell) is 1/90 [ho](#ho) or 10/9 [z](#z). Dec redefines a [knot](#knot) as 1 [𓂣](#ell)/[b](#b) or 10/9 [mv](#mv) and a [nautical mile](#nauticalmile) as 4000 [𓂣](#ell) or 10/9 miles.

| [US](#us) speed unit | [mv](#mv) | [sikm/🝮](#kmph) |
|----|----|----|
| 1.0253 [inches](https://en.wikipedia.org/wiki/Inch_per_second)/[s](#s) | 0.05625 | 0.09 |
| 1.0253 [feet](https://en.wikipedia.org/wiki/Foot_per_second)/[s](#s) | 0.675 | 1.08 |
| 1.0356 [miles](https://en.wikipedia.org/wiki/Miles_per_hour)/[🝮](#h) | 1 | 1.6 |
| 1.0253 yards/[s](#s) | 2.025 | 3.24 |

Table 6

#### 28 Are hectare acre

If we multiply a 1D unit by itself or raise it to the second power, we get a [bidimensional](https://en.wiktionary.org/wiki/bidimensional#:~:text=not%20comparable%29-,Two%2Ddimensional,-.) (2D) area unit. A [z²](#z2) is 16/81 [square (sq.) yards](https://en.wikipedia.org/wiki/Square_yard#:~:text=U.S.%20customary%20unit%20of%20area), 16/9 [sq. feet](https://en.wikipedia.org/wiki/Square_foot#:~:text=the%20area%20of%20a%20square%20with%20sides%20of%201%20foot), 1600 sq. [SI](#si) centimeters ([sicm²](#sicm2)), 16 sq. hands, or 256 sq. inches. A sq. magnazem ([Mz²](#Mz2)) is 16 [hectares](https://en.wikipedia.org/wiki/Hectare#:~:text=a%20square%20with%20100%2Dmetre%20sides), 40 [acres](https://en.wikipedia.org/wiki/Acre#:~:text=%20is-,a%20unit%20of%20land%20area,-used%20in%20the), 1600 [ares](https://en.wikipedia.org/wiki/Hectare#Are), or 10⁶ [z²](#z2). A sq. [mo](#mo) ([mo²](#mo2)) is 625 [sq. miles](https://en.wikipedia.org/wiki/Square_mile#:~:text=US%20unit%20of%20measure%20for%20area), 1600 sq. [SI](#si) [kilometers](https://en.wikipedia.org/wiki/Kilometre#:~:text=a%20unit%20of%20length%20in%20the%20International%20System%20of%20Units) ([sikm²](#sikm2)), or 10000 [Mz²](#Mz2).

| [US](#us) 2D unit | [cz²](#cz2) | [sicm²](#sicm2) |
|----|----|----|
| 0.9688 [sq. inches](https://en.wikipedia.org/wiki/Square_inch) | 39.0625 | 6.25 |
| 0.9688 [sq. feet](https://en.wikipedia.org/wiki/Square_foot) | 5625 | 900 |
| 0.9688 [sq. yards](https://en.wikipedia.org/wiki/Square_yard) | 50625 | 8100 |
| 0.9884 [acres](https://en.wikipedia.org/wiki/Acre) | 25×10⁷ | 4×10⁷ |
| 0.9884 [sq. miles](https://en.wikipedia.org/wiki/Square_mile) | 16×10¹⁰ | 2^(8×10)8^ |

Table 7

#### 29 Grain egg keg

[US](#us) customary tridimensional (3D) volume units tend to scale by [powers of two](https://en.wikipedia.org/wiki/Power_of_two#:~:text=a%20number%20of%20the%20form%202n%20where%20n%20is%20an%20integer). A cubic (cu.) decizem ([dz³](#dz3)) is like a double shot, either of espresso☕️or of liquor🥃, and is equal to 1 cu. naniorth ([no³](#no3)), 1 egg ([e](#e)), 1 [wine🍷glass](https://en.wikipedia.org/wiki/Wine_glass#Capacity_measure:~:text=2%20US%20customary%20fluid%20ounces), 2 ounces ([u](#u)), 4 tablespoons (table🥄), 64 cu. [SI](#si) centimeters ([sicm³](#sicm3)), 64 [SI](#si) milliliters ([siml](#siml)), 1000 drops ([g](#g)), or 1000 cu. centizem ([cz³](#cz3)).

The names in Tables [3](#tbl-sub) and [4](#tbl-mul) can be used on their own, just as kilo could refer to an [SI](#si) [kilogram](https://en.wikipedia.org/wiki/Kilogram#:~:text=the%20base%20unit%20of%20mass%20in%20the%20International%20System%20of%20Units) ([sikg](#sikg)) outside of Dec. A [sikg](#sikg) is 1000 [SI](#si) [grams](https://en.wikipedia.org/wiki/Gram#:~:text=a%20unit%20of%20mass%20in%20the%20International%20System%20of%20Units) ([sig](#sig)) or 15625 Dec grains ([g](#g)). By contrast, a Dec [liter](#liter) of water weighs 1024 [sig](#sig) or 16000 [g](#g). Whereas 15625 [g](#g) cannot be evenly halved: 15625 / 2 = 7812.5, we can evenly halve 16000 [g](#g) seven times: 16000 = 5³ × 2⁷.

Dec and [SI](#si) measurements of mass are based on volumes of water🌊. A [dz³](#dz3) of water weighs 1 [e](#e), 1/8 pounds, 64 [sig](#sig), or 1000 [g](#g). One [u](#u) of water weighs 1/16 pounds, 500 [g](#g), or 32 [sig](#sig). In Dec, [g](#g) is short for both [*granum*](https://en.wiktionary.org/wiki/granum) and [*gutta*](https://en.wiktionary.org/wiki/gutta), the Latin words for grain and drop, respectively. Similarly, the ounce symbol [u](#u) originates from [*uncia*](https://en.wiktionary.org/wiki/uncia), the Latin word for “a twelfth”.

When it is unclear whether [g](#g) refers to mass or volume, we can mark a volume with a cube ([🟶](#cube)) and a mass with scales ([⚖︎](#scales)). Whereas a cup of water is 4000 [g](#g) in terms of both mass and volume, a cup of flour could be specified in a recipe as either “4000 [g](#g) [🟶](#cube)” or “2100 [g](#g) [⚖︎](#scales)”, depending on whether it should be measured with a [weighing scale](https://en.wikipedia.org/wiki/Weighing_scale#Digital_kitchen_scale:~:text=a%20device%20used%20to%20measure%20weight%20or%20mass) or a [measuring cup](https://en.wikipedia.org/wiki/Measuring_cup#:~:text=used%20primarily%20to%20measure%20the%20volume%20of%20liquid%20or%20bulk%20solid%20cooking%20ingredients%20such%20as%20flour).

In Dec, 1 [liter](#liter) is 1 quart, 4 cups, 16 [e](#e), or 16000 [g](#g), and 1 [gram](#gram), the weight of a thousandth of a [liter](#liter) of water, is 1 tad or 16 [g](#g). Both the [gram](#gram) and [liter](#liter) are 1.024 times as large as their [SI](#si) counterparts: the [SI](#si) liter ([sil](#sil)) and the [sig](#sig). The link between Dec and [SI](#si) can be distilled down to three definitions: 1 [z](#z) is 0.4 [sim](#sim), 1 [e](#e) is 64 [sig](#sig), and 1 [🝰](#d) is 86400 [SI](#si) seconds ([sis](#sis)).

| [US](#us) unit | [g](#g) | [sig](#sig) or [siml](#siml) |
|----|----|----|
| 0.9877 [grains](https://en.wikipedia.org/wiki/Grain_(unit)) | 1 | 0.064 |
| 0.8310 [smidgens](https://en.wikipedia.org/wiki/Approximate_measures) | 2 | 0.128 |
| 0.96 [carats](https://en.wikipedia.org/wiki/Carat_(mass)) | 3 | 0.192 |
| 0.8310 [pinches](https://en.wikipedia.org/wiki/Approximate_measures) | 4 | 0.256 |
| 0.8310 [dashes](https://en.wikipedia.org/wiki/Approximate_measures) | 8 | 0.512 |
| 0.8310 [tads](https://en.wikipedia.org/wiki/Approximate_measures) | 16 | 1.024 |
| 0.8310 [bar🥄](https://en.wikipedia.org/wiki/Approximate_measures) | 32 | 2.048 |
| 0.8310 [tea🥄](https://en.wikipedia.org/wiki/Teaspoon) | 64 | 4.096 |
| 1.0820 [table🥄](https://en.wikipedia.org/wiki/Tablespoon) | 250 | 16 |
| 1.1288 [ounces](https://en.wikipedia.org/wiki/Ounce) | 500 | 32 |
| 1.1288 [eggs](https://en.wikipedia.org/wiki/Chicken_egg_sizes) | 1000 | 64 |
| 1.0820 [cups](https://en.wikipedia.org/wiki/Cup_(unit)) | 4000 | 256 |
| 1.1288 [pounds](https://en.wikipedia.org/wiki/Pound_(mass)) | 8000 | 512 |
| 1.0820 [pints](https://en.wikipedia.org/wiki/Pint) | 8000 | 512 |
| 1.0820 [quarts](https://en.wikipedia.org/wiki/Quart) | 16×10³ | 2¹⁰ |
| 1.0820 [gallons](https://en.wikipedia.org/wiki/Gallon) | 64×10³ | 2¹² |
| 1.0735 [kegs](https://en.wikipedia.org/wiki/Keg#Specifications_for_a_U.S._1%E2%81%842_barrel_keg) | 1×10⁶ | 2⁶×10³ |
| 1.0735 [barrels](https://en.wikipedia.org/wiki/Barrel_(unit)) | 2×10⁶ | 2⁷×10³ |
| 1.0735 [hogsheads](https://en.wikipedia.org/wiki/Hogshead) | 4×10⁶ | 2⁸×10³ |
| 1.1288 [tons](https://en.wikipedia.org/wiki/Short_ton) | 16×10⁶ | 2¹⁰×10³ |

Table 8

#### 30 Body mass index (BMI)

A [z³](#z3) of water weighs 64 [sikg](#sikg), 125 pounds, or 1000 [e](#e). If [Leonardo da Vinci](https://en.wikipedia.org/wiki/Leonardo_da_Vinci#:~:text=an%20Italian%20polymath%20of%20the%20High%20Renaissance)’s [Vitruvian Man](https://en.wikipedia.org/wiki/Vitruvian_Man#:~:text=a%20drawing%20by%20the%20Italian%20Renaissance%20artist%20and%20scientist%20Leonardo%20da%20Vinci) were 4 [z](#z) tall, we could measure 1 [z](#z) from his knees to his feet or from his elbows to his fingertips. If he also weighed 1000 [e](#e), his [body mass index](https://en.wikipedia.org/wiki/Body_mass_index#:~:text=the%20body%20mass%20divided%20by%20the%20square%20of%20the%20body%20height) ([BMI](#bmi)) would be 62.5 [e](#e) per [z²](#z2) ([e](#e)/[z²](#z2)) or 25 [sikg](#sikg) per [sim²](#sim2) ([sikg](#sikg)/[sim²](#sim2)), which is the lowest [BMI](#bmi) that is categorized as [overweight](https://en.wikipedia.org/wiki/Overweight#:~:text=person%27s%20height%E2%80%94is-,between%2025%E2%80%9330%C2%A0kg/m2,-%3B%20BMIs%20above%2030).

[![](../asset/vitruvianMan.svg)](../asset/vitruvianMan.svg) [Wikimedia](https://commons.wikimedia.org/wiki/File:Da_Vinci_Vitruve_Luc_Viatour_2.svg)

A normal [BMI](#bmi) ranges from 46.25 to under 62.5 [e](#e)/[z²](#z2) or 18.5 to under 25 [sikg](#sikg)/[sim²](#sim2). An obese [BMI](#bmi) is above 75 [e](#e)/[z²](#z2) or 30 [sikg](#sikg)/[sim²](#sim2). Severe obesity is defined as a [BMI](#bmi) above 100 [e](#e)/[z²](#z2) or 40 [sikg](#sikg)/[sim²](#sim2). A person with the weight and height selected by the range inputs below would be considered : [e](#e) / [z²](#z2) = [e](#e)/[z²](#z2) = [sikg](#sikg) / [sim²](#sim2) = [sikg](#sikg)/[sim²](#sim2).

#### 31 Force energy power

A person whose [mass](https://en.wikipedia.org/wiki/Mass#:~:text=the%20strength%20of%20an%20object%27s%20gravitational%20attraction%20to%20other%20bodies) is 1000 [e](#e) presses on the ground with a [force](https://en.wikipedia.org/wiki/Force) of 1000 [🜃](#grav)×[e](#e). Dec bases a unit of force called a gravegg ([Ge](#Ge)) on the [weight](https://en.wikipedia.org/wiki/Weight) of an [e](#e). A [Ge](#Ge) is roughly 0.63 [SI](#si) newtons ([siN](#siN)). Lifting an [e](#e) one [z](#z) takes one [Ge](#Ge)×[z](#z) of [energy](https://en.wikipedia.org/wiki/Energy), which Dec calls a “grav egg zem” ([Gez](#Gez)). A [Gez](#Gez) is 0.25 [joules](https://en.wikipedia.org/wiki/Joule#:~:text=%28%20is%20the-,unit%20of%20energy,-in%20the%20International) ([J](#J)), 2.5 million (10⁶) [erg](https://en.wikipedia.org/wiki/Erg_%28unit%29#:~:text=10%E2%88%927%C2%A0joules%20%28100%C2%A0nJ%29), or 1.5625 quintillion (10¹⁸) [electronvolts](https://en.wikipedia.org/wiki/Electronvolt#:~:text=the%20amount%20of%20kinetic%20energy%20gained%20by%20a%20single%20electron%20accelerating%20through%20an%20electric%20potential%20difference%20of%20one%20volt%20in%20a%20vacuum).

Dec defines a joule as 4 [Gez](#Gez), about 1.004 [siJ](#siJ), and a [calorie](#calorie) as 4 [J](#J) or 16 [Gez](#Gez), about 4.02 [siJ](#siJ), which is the heat that warms 15 [g](#g) of water by 1 [°C](#degc) at about 17 [°C](#degc). A [Calorie](#calorie), the unit on food labels, is 1000 calories or 16000 [Gez](#Gez). For [power](https://en.wikipedia.org/wiki/Power_(physics)), Dec uses the joule a beat ([Jab](#Jab)) by default, which is 1 [J](#J) per [b](#b) or 4 [Gez](#Gez) per [b](#b), about 1.16 [SI](#si) watts ([siW](#siW)). Dec also offers the [watt](#watt), which is 1 [J](#J) per [s](#s), about 1.05 [siW](#siW), so 1 [Jab](#Jab) is 10/9 watts. Averaged over a whole day, a person who eats 2000 [Calories](#calorie) uses 80 [Jab](#Jab) or about 89 watts, roughly the power of an old 100 [siW](#siW) [incandescent light bulb](https://en.wikipedia.org/wiki/Incandescent_light_bulb)💡, which uses about 96 watts. Since 1 [🜃](#grav) is 18.3 [z](#z)×[p](#p)², these units can also be written without the [🜃](#grav): 1 [Ge](#Ge) is 18.3 [e](#e)×[z](#z)×[p](#p)², 1 [Gez](#Gez) is 18.3 [e](#e)×[z](#z)²×[p](#p)², and 1 [Jab](#Jab) is 73.2 [e](#e)×[z](#z)²×[p](#p)³.

Basing force on weight has a benefit and a cost. The benefit is that weight and lifting need no conversion factor: an object with a mass of 1000 [e](#e) weighs 1000 [Ge](#Ge), and lifting it 1 [z](#z) takes 1000 [Gez](#Gez). Force is equally simple when acceleration is measured in [🜃](#grav): accelerating 1000 [e](#e) at 0.5 [🜃](#grav) takes 500 [Ge](#Ge). The cost is a factor of 18.3 when motion is measured in [mv](#mv). For example, kinetic energy in [Gez](#Gez) is mass in [e](#e) times the square of speed in [mv](#mv) divided by 36.6, which is 2 × 18.3. A person whose mass is 1000 [e](#e) and who walks at 3 [mv](#mv) has a [kinetic energy](https://en.wikipedia.org/wiki/Kinetic_energy) of 1000 × 3² / 36.6 ≈ 246 [Gez](#Gez). The coherent units above are on the same scale as [mv](#mv): the same person has a kinetic energy of 1000 × 3² / 2 = 4500 [e](#e)×[z](#z)²×[p](#p)². Coherent units do not remove the cost, because anyone who calculates kinetic energy has to choose between dealing with the factor of 18.3 and giving up [Ge](#Ge) and [Gez](#Gez). Dec accepts this cost because people lift things more often than they calculate kinetic energy.

#### 32 Temperature and heat

Temperature🌡️is one quantity that Dec leaves alone. Dec measures temperature in [°C](#degc), so water freezes at 0 [°C](#degc) and boils at about 100 [°C](#degc) at sea level. A [kelvin](#kelvin) is the same size as a [°C](#degc), but the [kelvin](#kelvin) scale starts at [absolute zero](https://en.wikipedia.org/wiki/Absolute_zero), the lowest possible temperature, so 0 [°C](#degc) is 273.15 [kelvins](#kelvin).

Heat is energy that flows from a warmer object to a cooler one. A [Calorie](#calorie) is the heat that warms about 15 [e](#e) of water by 1 [°C](#degc), so warming a [liter](#liter), which is 16 [e](#e), from 20 [°C](#degc) to 100 [°C](#degc) takes about 85 [Calories](#calorie) or 341000 [J](#J). A kettle🫖with a power of 1300 [Jab](#Jab) can do this in about 263 [b](#b), less than 3 [m🝰](#md).

#### 33 Volt ampere ohm

Electricity⚡️is the flow of [electric charge](https://en.wikipedia.org/wiki/Electric_charge), a property of [electrons](https://en.wikipedia.org/wiki/Electron) and other particles. Electricity in a wire is similar to water in a pipe🚰. Charge is like the amount of water, [current](https://en.wikipedia.org/wiki/Electric_current) is like the flow rate of the water, [voltage](https://en.wikipedia.org/wiki/Voltage) is like the pressure that pushes the water, and [resistance](https://en.wikipedia.org/wiki/Electrical_resistance_and_conductance) is like the narrowness of the pipe.

Dec measures charge in [coulombs](#coulomb). The charge of exactly 10²⁰ electrons is 16 [coulombs](#coulomb), so a [coulomb](#coulomb) is the charge of 6.25×10¹⁸ electrons, about 1.001 [SI](#si) coulombs ([siC](#siC)). Dec measures current in [coulombs](#coulomb) a [beat](#b) ([Cab](#Cab)). A [Cab](#Cab) is 1 [coulomb](#coulomb) per [b](#b), about 1.16 [SI](#si) amperes ([siA](#siA)). An [ampere](#ampere) is 1 [coulomb](#coulomb) per [s](#s), about 1.04 [siA](#siA). A [volt](#volt), the unit of voltage, is 1 [J](#J) per [coulomb](#coulomb), about 1.003 [SI](#si) volts ([siV](#siV)). In other words, voltage tells us how much energy each [coulomb](#coulomb) delivers. An [ohm](#ohm), the unit of resistance, is 1 [volt](#volt) per [ampere](#ampere), about 0.96 [SI](#si) ohms ([siΩ](#siohm)).

Two equations connect these units. [Ohm’s law](https://en.wikipedia.org/wiki/Ohm%27s_law) states that voltage is current multiplied by resistance, so 1 [volt](#volt) pushes 1 [ampere](#ampere) through 1 [ohm](#ohm). [Electric power](https://en.wikipedia.org/wiki/Electric_power) is voltage multiplied by current, so 1 [Jab](#Jab) is 1 [volt](#volt) × 1 [Cab](#Cab), just as 1 [watt](#watt) is 1 [volt](#volt) × 1 [ampere](#ampere). A 120 [siV](#siV) electrical outlet🔌 supplies about 119.7 [volts](#volt), so an old 100 [siW](#siW) light bulb💡 draws about 0.8 [amperes](#ampere), uses about 96 [watts](#watt), and has a resistance of about 150 [ohms](#ohm) when it is lit.

By default, Dec measures power in [Jab](#Jab) and current in [Cab](#Cab), because both are based on [b](#b). Dec also offers the watt and the [ampere](#ampere), which are based on [s](#s) and are within 5% of their [SI](#si) counterparts. The two pairs convert by the same factor: 1 [Jab](#Jab) is 10/9 watts and 1 [Cab](#Cab) is 10/9 [amperes](#ampere). The [ohm](#ohm) is based on the [ampere](#ampere), so [Ohm’s law](https://en.wikipedia.org/wiki/Ohm%27s_law) takes [amperes](#ampere).

The capacity of a battery🔋 is often given in [ampere-hours](https://en.wikipedia.org/wiki/Ampere-hour). A battery with a capacity of 5 ampere-hours can supply 1 [ampere](#ampere) for 5 [🝮](#h) or 5 [amperes](#ampere) for 1 [🝮](#h). An ampere-hour is 3600 coulombs in both Dec and [SI](#si), because there are 3600 seconds in an hour in both systems, so battery capacities differ by only about 0.14%.

#### 34 Cost of electricity

Electric companies charge for energy, which is power multiplied by time. They usually measure it in thousands of [watt-hours](https://en.wikipedia.org/wiki/Kilowatt-hour). In Dec, 1000 watt-hours is 3.6 million [J](#J), about 0.4% more than in [SI](#si). An appliance that uses 1 [Jab](#Jab) for 1 [🝰](#d) uses 10⁵[J](#J), because there are 10⁵[b](#b) in a [🝰](#d), so 1000 watt-hours is exactly 36 [Jab](#Jab) for 1 [🝰](#d).

This makes it easy to estimate the cost💰of running an appliance. If 1000 watt-hours cost 18 cents, 1 [Jab](#Jab) costs half a cent per [🝰](#d). At that price, a refrigerator that averages 36 [Jab](#Jab) costs 18 cents per [🝰](#d), an old 100 [siW](#siW) light bulb💡, which uses about 86 [Jab](#Jab), costs about 43 cents per [🝰](#d), and a 15 [siW](#siW) [LED](https://en.wikipedia.org/wiki/LED_lamp) bulb that is just as bright, at about 13 [Jab](#Jab), costs about 6 cents per [🝰](#d).

#### 35 Centizem centimeter inch

The length of the ruler📏depicted in the image below is 1 [dz](#dz), 1 [no](#no), 4 [SI](#si) centimeters ([sicm](#sicm)), or 8/5 inches ([i](#i)). The shortest length that the depicted ruler could measure is 1/2 [mz](#mz), 1/5 [SI](#si) millimeters, 1/125 [i](#i), or 1/127 [US](#us) customary inches. A [US](#us) customary inch is 127/2 [mz](#mz), 127/5 [SI](#si) millimeters, or 127/125 [i](#i). An inch is 5/2 [sicm](#sicm). A [sicm](#sicm) is 5/2 [cz](#cz). A [z](#z) is 4 [sidm](#sidm) or 16 [i](#i).

[![](../asset/ruler1dz.svg)](../asset/ruler1dz.svg) [Wikimedia](https://commons.wikimedia.org/wiki/File:Ruler_illustration.svg)

#### 36 One four sixteen

The numbers 1, 4, and 16 form a pattern that connects [US](#us) customary, Dec, and [SI](#si) units. In each row of [Table 9](#tbl-ofs) below⬇️, 1 of the first unit is equal to 4 of the second unit and 16 of the third unit. For example, 1 [z](#z) is 4 [sidm](#sidm) or 16 [i](#i), 1 mile is 4 [Mz](#Mz) or 16 [SI](#si) hectometers ([sihm](#sihm)), and 1 [calorie](#calorie) is 4 [J](#J) or 16 [Gez](#Gez).

| quantity | 1 | 4 | 16 |
|----|----|----|----|
| length | [z](#z) | [sidm](#sidm) | [i](#i) |
| distance | mile | [Mz](#Mz) | [sihm](#sihm) |
| speed | mile/[🝮](#h) | [Mz](#Mz)/[🝮](#h) | [sihm](#sihm)/[🝮](#h) |
| area | sq. mile | [quarter sections](https://en.wikipedia.org/wiki/Section_(United_States_land_surveying)) | [Mz²](#Mz2) |
| volume | gallon | [liters](#liter) | [cups](#cup) |
| volume | [liter](#liter) | [cups](#cup) | [e](#e) |
| volume | [cup](#cup) | [e](#e) | table🥄 |
| volume | tea🥄 | tads | pinches |
| volume | bar🥄 | dashes | smidgens |
| mass | ton | hogsheads | kegs |
| mass | pound | quarter pounds | [u](#u) |
| energy | [calorie](#calorie) | [J](#J) | [Gez](#Gez) |
| power | [calorie](#calorie)/[b](#b) | [Jab](#Jab) | [Gez](#Gez)/[b](#b) |
| pressure | [z](#z) of water | magna­pascals | [inches of water](https://en.wikipedia.org/wiki/Inch_of_water) |

Table 9

The 4 in the length and distance patterns exists because a quarter meridian is ~10⁷ [sim](#sim) long, whereas an [o](#o), a full circle, is 10⁸ [z](#z) long. Many of the other patterns come from halving a unit twice to get 4 parts and twice more to get 16 parts.

The energy pattern follows from the volume pattern. [Liter](#liter) and [quart](#quart) are two names for the same unit, 4 [cups](#cup) or 16 [e](#e). A [calorie](#calorie) lifts a [liter](#liter) or [quart](#quart) of water 1 [z](#z), a [J](#J) lifts a [cup](#cup) of water 1 [z](#z), and a [Gez](#Gez) lifts an [e](#e) of water 1 [z](#z). Lifting the same amounts of water 1 [z](#z) every [b](#b) takes 1 [calorie](#calorie) per [b](#b), 1 [Jab](#Jab), and 1 [Gez](#Gez) per [b](#b) of power.

The [pressure](https://en.wikipedia.org/wiki/Pressure) pattern follows from the length pattern, because pressure can be measured by the height of a column of water. A [pascal](#pascal) is 1 milijoule per [liter](#liter), about 0.98 [SI](#si) [pascals](https://en.wikipedia.org/wiki/Pascal_(unit)) ([siPa](#siPa)), and a magnapascal is the pressure of 1 [sidm](#sidm) or 4 [i](#i) of water.

#### 37 Pascal bar atmosphere

A [bar](#bar) is 100 magnapascals, the [pressure](https://en.wikipedia.org/wiki/Pressure) of 25 [z](#z) of water, and an [atmosphere](https://en.wikipedia.org/wiki/Atmosphere_(unit)) is another name for a [bar](#bar), just as a [liter](#liter) is another name for a quart. The [standard atmosphere](https://en.wikipedia.org/wiki/Standard_atmosphere_(unit)), which is close to the mean air pressure at sea level🌊, is about 1.033 [bars](#bar). A pound per square inch ([psi](#psi)) is 8192 (2¹³) [pascals](#pascal) or 2.048 [z](#z) of water, about 1.165 times as large as its [US](#us) customary counterpart, because the pound is heavier and the inch is shorter in Dec. A [bar](#bar) is therefore about 12.2 [psi](#psi). An [inch of mercury](https://en.wikipedia.org/wiki/Inch_of_mercury) is about 0.85 [z](#z) of water or 3.4 magnapascals, and an [SI](#si) [millimeter of mercury](https://en.wikipedia.org/wiki/Millimetre_of_mercury) ([mmHg](#mmHg)) is about 136 [pascals](#pascal). A [blood pressure](https://en.wikipedia.org/wiki/Blood_pressure) of 120/80 [mmHg](#mmHg) is about 16/11 magnapascals.

#### 38 Density and flow

[Density](https://en.wikipedia.org/wiki/Density) is mass divided by volume. Since Dec bases its units of mass on volumes of water, the density of water is 1 [g](#g)/[cz³](#cz3), 1 [e](#e)/[dz³](#dz3), or 1 keg/[z³](#z3). Things that are less dense than water, such as ice🧊 at about 0.92 [e](#e)/[dz³](#dz3), float in it, while things that are denser than water, such as gold🥇 at about 19.3 [e](#e)/[dz³](#dz3), sink. The air at sea level is roughly 800 times less dense than water, at about 1.2 [e](#e)/[z³](#z3). If something is labeled with both a volume and a mass, dividing the mass by the volume gives its density: flour labeled [🟶](#cube): 4000 [g](#g) and [⚖︎](#scales): 2100 [g](#g) has a density of about 0.53 [g](#g)/[cz³](#cz3).

[Flow rate](https://en.wikipedia.org/wiki/Volumetric_flow_rate) is volume divided by time, which Dec measures in [liters](#liter) per [b](#b). A shower🚿 with a flow rate of 0.1 [liters](#liter) per [b](#b) uses 100 [liters](#liter) of water in 10 [m🝰](#md). A gallon per [′](#m) is 0.06 [liters](#liter) per [b](#b).

#### 39 Mole and molarity

A [mole](#mole) is a number of particles, just as a dozen is a number of eggs🥚. There are as many particles in a [mole](#mole) as there are [daltons](https://en.wikipedia.org/wiki/Dalton_(unit)), also called atomic mass units, in a [gram](#gram), about 6.167×10²³. This definition lets us weigh particles instead of counting them: a molecule of water has a mass of about 18.02 daltons, so a [mole](#mole) of water has a mass of about 18.02 [grams](#gram), and a [liter](#liter) of water contains about 55.5 [moles](#mole).

A [mole](#mole), a [gram](#gram), and a [liter](#liter) are each exactly 1.024 times as large as their [SI](#si) counterparts, so the ratios between them do not change. Grams per mole, moles per liter, and [pH](https://en.wikipedia.org/wiki/PH), which is based on the [moles](#mole) of hydrogen ions in each [liter](#liter), all keep their familiar values in Dec. The atomic masses in the [periodic table](https://en.wikipedia.org/wiki/Periodic_table) work in Dec without any conversion.

#### 40 Miles per gallon

[Fuel economy](https://en.wikipedia.org/wiki/Fuel_economy_in_automobiles) is distance divided by the volume of fuel used to travel it. A mile per gallon is 62500 [z](#z) per keg. Grandpa Simpson’s car🚗 gets 40 rods to the hogshead, which is 500 [z](#z) per 4 kegs, 125 [z](#z) per keg, or 0.002 miles per gallon. If a car that gets 1 mile per gallon left its fuel⛽️ behind as a thread along the road, the thread would be 4 [mz](#mz) wide and 4 [mz](#mz) tall.

#### 41 Momentum torque rotation

[Momentum](https://en.wikipedia.org/wiki/Momentum) is mass multiplied by velocity. A person whose mass is 1000 [e](#e) and who walks🚶at 3 [mv](#mv) has a momentum of 3000 [e](#e)×[mv](#mv), twice as much as a 100 [e](#e) bowling ball🎳 that rolls at 15 [mv](#mv). A force of 1 [Ge](#Ge) changes the momentum of an object by 18.3 [e](#e)×[mv](#mv) every [b](#b).

[Torque](https://en.wikipedia.org/wiki/Torque) is force multiplied by its distance from the axis of rotation. Dec measures both energy and torque in [Gez](#Gez), because both are a force multiplied by a distance. A foot is 0.75 [z](#z) and a pound weighs 8 [Ge](#Ge), so in terms of torque, a foot-pound is exactly 6 [Gez](#Gez).

[Rotation speed](https://en.wikipedia.org/wiki/Rotational_speed) is the number of turns divided by time. The Earth🌍 makes about 1 turn per [🝰](#d) and a [long-playing record](https://en.wikipedia.org/wiki/LP_record) makes 48000 turns per [🝰](#d), 32 turns per [′](#m), or 0.48 turns per [b](#b).

#### 42 Intensity of sunlight

The [intensity](https://en.wikipedia.org/wiki/Solar_irradiance) of sunlight☀️ is power divided by area. Direct sunlight delivers about 187 [Jab](#Jab) to each [z²](#z2) above the atmosphere of the Earth and up to about 138 [Jab](#Jab) to each [z²](#z2) on the ground, which is more than the 80 [Jab](#Jab) used by a person who eats 2000 [Calories](#calorie) a day. A solar panel that converts a fifth of this sunlight into electricity would generate about 28 [Jab](#Jab) per [z²](#z2).

#### 43 Turn sphere steradian

A turn measures an angle by comparing it to a full circle. A [solid angle](https://en.wikipedia.org/wiki/Solid_angle) measures how much of our view something fills in every direction, so Dec compares it to a full [sphere](#sphere). The sky above a flat horizon is half a [sphere](#sphere), and a room fills an entire [sphere](#sphere) around the people inside it. The [SI](#si) unit of solid angle is the [steradian](https://en.wikipedia.org/wiki/Steradian), which is to the [sphere](#sphere) as the radian is to the turn. There are 𝜏 radians in a turn and 2𝜏 or 4𝜋 steradians in a [sphere](#sphere), so a steradian is about 0.08 [spheres](#sphere).

The Sun☀️ is about 1.5 [₥](#mt) wide in the sky, but it fills only about 5.4 millionths of a [sphere](#sphere). It would take about 92000 Suns to cover the half [sphere](#sphere) of sky above us.

#### 44 Candela lumen lux

[Watts](#watt) and [Jab](#Jab) measure all light equally, but our eyes👀are most sensitive to green light and cannot see infrared or ultraviolet light at all. A [lumen](#lumen) measures light as it appears to the human eye. A [candela](#candela), which is roughly the brightness of a candle🕯️, is 1 [lumen](#lumen) per [steradian](https://en.wikipedia.org/wiki/Steradian). Dec does not redefine either unit, so the [lumens](#lumen) on a light bulb💡package are the same in Dec and [SI](#si). One [watt](#watt) of the green light that our eyes see best is about 714 [lumens](#lumen).

[Illuminance](https://en.wikipedia.org/wiki/Illuminance) is the amount of visible light that lands on a surface, which Dec measures in [lumens](#lumen) per [z²](#z2). A [z²](#z2) is 0.16 square [SI](#si) meters, so 1 [lumen](#lumen) per [z²](#z2) is exactly 6.25 [SI](#si) [lux](https://en.wikipedia.org/wiki/Lux). An office lit at 500 [SI](#si) lux receives 80 [lumens](#lumen) per [z²](#z2).

#### 45 Decibel and loudness

Like light, sound🔊delivers power to an area, so Dec can measure the [intensity of sound](https://en.wikipedia.org/wiki/Sound_intensity) in [Jab](#Jab) per [z²](#z2). The loudest sounds that people can tolerate are about a trillion times as intense as the faintest sounds that they can hear, so it is easier to count powers of ten. A [bel](https://en.wikipedia.org/wiki/Decibel) is a tenfold change in intensity and a [decibel](#decibel) is a tenth of a bel, just as an [octave](#chroma) is a twofold change in frequency and a [decioctave](#dchroma) is a tenth of an [octave](#chroma). Dec does not redefine the [decibel](#decibel), because it is a ratio and its name already starts with the Dec prefix deci.

The [loudness](https://en.wikipedia.org/wiki/Loudness) of a sound is usually described by how many [decibels](#decibel) it is above the faintest sound that people can hear, which is 0 [decibels](#decibel). A conversation💬 at 60 [decibels](#decibel) is 10⁶ times as intense as that sound. A painfully loud sound at 120 [decibels](#decibel) is 10¹² times as intense, but it still delivers only about 0.14 [Jab](#Jab) per [z²](#z2), a thousandth of the intensity of direct sunlight☀️on the ground.

Our ears👂do not perceive ten times the intensity as ten times the loudness. An increase of 10 [decibels](#decibel) sounds roughly twice as loud, and an increase of 3 [decibels](#decibel), which is about twice the intensity, is only slightly louder. Sound that spreads out evenly over a [sphere](#sphere) has a quarter of the intensity at twice the distance, so moving twice as far away from a small source of sound makes it about 6 [decibels](#decibel) quieter.

#### 46 SI base units

The [SI](#si) is built on seven [base units](https://en.wikipedia.org/wiki/SI_base_unit). [Table 10](#tbl-sbu) below⬇️shows what Dec does with each one. Dec replaces two of them, redefines three, and keeps two. The last column lists the size of the Dec unit in terms of the [SI](#si) unit.

| [SI](#si) unit | Dec unit            | change    |   size |
|----------------|---------------------|-----------|-------:|
| meter          | [z](#z)             | replaced  |    0.4 |
| kilogram       | [e](#e)             | replaced  |  0.064 |
| second         | [second](#s)        | redefined |   0.96 |
| ampere         | [ampere](#ampere)   | redefined | ~1.043 |
| mole           | [mole](#mole)       | redefined |  1.024 |
| kelvin         | [kelvin](#kelvin)   | kept      |      1 |
| candela        | [candela](#candela) | kept      |      1 |

Table 10

Three of the changes are linked. The [SI](#si) kilogram, which is 1000 [SI](#si) grams, has no Dec counterpart, but a Dec [gram](#gram) is 1.024 [SI](#si) grams, so the [mole](#mole) grows by the same amount. The [ampere](#ampere) changes because Dec redefines both the [second](#s) and the [coulomb](#coulomb).

#### 47 Claude Boniface Collignon

In 1788, [Claude Boniface Collignon](https://en.wikipedia.org/wiki/Claude_Boniface_Collignon#:~:text=a%20French%20attorney%20who%20contributed%20to%20scientific%20and%20social%20reforms%20in%20the%20time%20of%20the%20French%20Revolution) proposed measuring length in [dz](#dz) or [no](#no) and tracking time in dekadays ([D🝰](#Dd)), [d🝰](#dd), [m🝰](#md), [h🝰](#hd), and nanidays ([n🝰](#nd))[^3]. On 2025+039, while searching for units akin to [o](#o) and [z](#z), I noticed the definition of a zem, 1 [z](#z) = 10⁻⁸ [o](#o) = 40 [sicm](#sicm), in a table of [ten possible length units](https://www.roma1.infn.it/~dagos/history/sm/node12.html) from an [arXiv](https://arxiv.org/abs/physics/0412078) [article](https://www.roma1.infn.it/~dagos/history/sm/sm.html) entitled “Why does the meter beat the second?”[^4].

#### Summary

This article introduces the Dec measurement system and describes how Dec uses the properties of the planet Earth to define units based on turns for geographic coordinates, compass directions, distances, speeds, accelerations, areas, volumes, weights, frequencies, wavelengths, and periods. The orth, vel, grav, day, and year come from the size, rotation, gravity, and orbit of the Earth. Dec units can be combined with unit prefixes to form multiples or submultiples. Each power of ten from 10⁻⁹ to 10⁹ has one letter, lowercase for the submultiple and uppercase for the multiple, and two names: a long name that serves as a prefix, such as mili or magna, and a short name that stands alone for a turn submultiple or multiple, such as mil or magn. Every unit has a multiplicative inverse: the quotidie ([q](#q)) is the inverse of the day, the perbeat ([p](#p)) is the inverse of the beat, and the tar ([ʌ](#tar)), a unit of slowness, is the inverse of the vel (v).

Dec builds its units of force, energy, power, and pressure on the weight of an [e](#e) of water: a gravegg is the weight of an [e](#e), a [Gez](#Gez) lifts an [e](#e) 1 [z](#z), a [J](#J) lifts a [cup](#cup), and a [calorie](#calorie) lifts a [liter](#liter). The electrical units combine the [J](#J) with the [coulomb](#coulomb), which is redefined so that 16 [coulombs](#coulomb) are the charge of 10²⁰ electrons. The [kelvin](#kelvin), the [candela](#candela), and the [lumen](#lumen) are the same in Dec and [SI](#si). Many everyday units follow the pattern of 1, 4, and 16 in [Table 9](#tbl-ofs).

Dec attempts to bridge the gap, improve interoperability, and facilitate conversion between the [US](#us) customary and [SI](#si) measurement systems by redefining units. In Dec, [s](#s) are 4% shorter than in [SI](#si), but there are 60 [s](#s) per [′](#m) and 60 [′](#m) per [🝮](#h) in both systems. Rather than combining [s](#s) with [′](#m) and [🝮](#h), it is simpler to pair [s](#s) with [m🝰](#md). By default, Dec uses [b](#b) instead of [s](#s). [Liters](#liter) and [grams](#gram) are 2.4% larger in Dec than in [SI](#si), so that a [liter](#liter) is exactly 4 cups or 16 [e](#e). [Moles](#mole) are larger by the same amount, which preserves familiar values such as grams per mole, moles per liter, and pH.

Decolor labels can convey an impression of a value at a glance👀. Dechime labels allow us to estimate and compare values without even having to look at them🙈. Both types of labels can help avoid confusion when [decimal separators](https://en.wikipedia.org/wiki/Decimal_separator#:~:text=In%20English%2Dspeaking%20countries%2C%20the%20decimal%20point%20is%20usually%20a%20small%20dot%20%28.%29%20placed%20either%20on%20the%20baseline) appear, disappear, or move due to a measurement unit change such as the addition, removal, or replacement of a unit prefix.

#### Next

Now that you have had a taste👅of Dec, I hope that you are hungry🤤for more! If so, dive🤿deeper by reading my articles on Dec [dates](../dec/date), [times](../dec/time), and [snaps](../dec/snap). My [filter](../quarto/filter) and [include](../quarto/include) articles discuss the [Quarto](../quarto) publishing system and how I customize my Quarto website to display a Dec [snap](../dec/snap) in the [navigation bar](https://en.wikipedia.org/wiki/Navigation_bar#:~:text=a%20section%20of%20a%20graphical%20user%20interface%20intended%20to%20aid%20visitors%20in%20accessing%20information) and Dec [dates](../dec/date) in the [article list](../list) and [title blocks](https://quarto.org/docs/authoring/title-blocks).

![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iOTA5Ljg0Mzc1IiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHhsaW5rPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5L3hsaW5rIiBjbGFzcz0iZmxvd2NoYXJ0IGRlY25hdi1zdmciIHZpZXdib3g9IjAgMCA5MDkuODQzNzUgMjIyIiByb2xlPSJncmFwaGljcy1kb2N1bWVudCBkb2N1bWVudCIgYXJpYS1yb2xlZGVzY3JpcHRpb249ImZsb3djaGFydC12MiIgaGVpZ2h0PSIyMjIiPgo8Zz48bWFya2VyIGlkPSJtZXJtYWlkLTE3ODk3OTYwNTczNTlfZmxvd2NoYXJ0LXYyLXBvaW50RW5kIiBjbGFzcz0ibWFya2VyIGZsb3djaGFydC12MiIgdmlld2JveD0iMCAwIDEwIDEwIiByZWZ4PSI1IiByZWZ5PSI1IiBtYXJrZXJ1bml0cz0idXNlclNwYWNlT25Vc2UiIG1hcmtlcndpZHRoPSI4IiBtYXJrZXJoZWlnaHQ9IjgiIG9yaWVudD0iYXV0byI+PHBhdGggZD0iTSAwIDAgTCAxMCA1IEwgMCAxMCB6IiBjbGFzcz0iYXJyb3dNYXJrZXJQYXRoIiBzdHlsZT0ic3Ryb2tlLXdpZHRoOiAxOyBzdHJva2UtZGFzaGFycmF5OiAxLCAwOyIgLz48L21hcmtlcj48bWFya2VyIGlkPSJtZXJtYWlkLTE3ODk3OTYwNTczNTlfZmxvd2NoYXJ0LXYyLXBvaW50U3RhcnQiIGNsYXNzPSJtYXJrZXIgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTAgMTAiIHJlZng9IjQuNSIgcmVmeT0iNSIgbWFya2VydW5pdHM9InVzZXJTcGFjZU9uVXNlIiBtYXJrZXJ3aWR0aD0iOCIgbWFya2VyaGVpZ2h0PSI4IiBvcmllbnQ9ImF1dG8iPjxwYXRoIGQ9Ik0gMCA1IEwgMTAgMTAgTCAxMCAwIHoiIGNsYXNzPSJhcnJvd01hcmtlclBhdGgiIHN0eWxlPSJzdHJva2Utd2lkdGg6IDE7IHN0cm9rZS1kYXNoYXJyYXk6IDEsIDA7IiAvPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NjA1NzM1OV9mbG93Y2hhcnQtdjItY2lyY2xlRW5kIiBjbGFzcz0ibWFya2VyIGZsb3djaGFydC12MiIgdmlld2JveD0iMCAwIDEwIDEwIiByZWZ4PSIxMSIgcmVmeT0iNSIgbWFya2VydW5pdHM9InVzZXJTcGFjZU9uVXNlIiBtYXJrZXJ3aWR0aD0iMTEiIG1hcmtlcmhlaWdodD0iMTEiIG9yaWVudD0iYXV0byI+PGNpcmNsZSBjeD0iNSIgY3k9IjUiIHI9IjUiIGNsYXNzPSJhcnJvd01hcmtlclBhdGgiIHN0eWxlPSJzdHJva2Utd2lkdGg6IDE7IHN0cm9rZS1kYXNoYXJyYXk6IDEsIDA7Ij48L2NpcmNsZT48L21hcmtlcj48bWFya2VyIGlkPSJtZXJtYWlkLTE3ODk3OTYwNTczNTlfZmxvd2NoYXJ0LXYyLWNpcmNsZVN0YXJ0IiBjbGFzcz0ibWFya2VyIGZsb3djaGFydC12MiIgdmlld2JveD0iMCAwIDEwIDEwIiByZWZ4PSItMSIgcmVmeT0iNSIgbWFya2VydW5pdHM9InVzZXJTcGFjZU9uVXNlIiBtYXJrZXJ3aWR0aD0iMTEiIG1hcmtlcmhlaWdodD0iMTEiIG9yaWVudD0iYXV0byI+PGNpcmNsZSBjeD0iNSIgY3k9IjUiIHI9IjUiIGNsYXNzPSJhcnJvd01hcmtlclBhdGgiIHN0eWxlPSJzdHJva2Utd2lkdGg6IDE7IHN0cm9rZS1kYXNoYXJyYXk6IDEsIDA7Ij48L2NpcmNsZT48L21hcmtlcj48bWFya2VyIGlkPSJtZXJtYWlkLTE3ODk3OTYwNTczNTlfZmxvd2NoYXJ0LXYyLWNyb3NzRW5kIiBjbGFzcz0ibWFya2VyIGNyb3NzIGZsb3djaGFydC12MiIgdmlld2JveD0iMCAwIDExIDExIiByZWZ4PSIxMiIgcmVmeT0iNS4yIiBtYXJrZXJ1bml0cz0idXNlclNwYWNlT25Vc2UiIG1hcmtlcndpZHRoPSIxMSIgbWFya2VyaGVpZ2h0PSIxMSIgb3JpZW50PSJhdXRvIj48cGF0aCBkPSJNIDEsMSBsIDksOSBNIDEwLDEgbCAtOSw5IiBjbGFzcz0iYXJyb3dNYXJrZXJQYXRoIiBzdHlsZT0ic3Ryb2tlLXdpZHRoOiAyOyBzdHJva2UtZGFzaGFycmF5OiAxLCAwOyIgLz48L21hcmtlcj48bWFya2VyIGlkPSJtZXJtYWlkLTE3ODk3OTYwNTczNTlfZmxvd2NoYXJ0LXYyLWNyb3NzU3RhcnQiIGNsYXNzPSJtYXJrZXIgY3Jvc3MgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTEgMTEiIHJlZng9Ii0xIiByZWZ5PSI1LjIiIG1hcmtlcnVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgbWFya2Vyd2lkdGg9IjExIiBtYXJrZXJoZWlnaHQ9IjExIiBvcmllbnQ9ImF1dG8iPjxwYXRoIGQ9Ik0gMSwxIGwgOSw5IE0gMTAsMSBsIC05LDkiIGNsYXNzPSJhcnJvd01hcmtlclBhdGgiIHN0eWxlPSJzdHJva2Utd2lkdGg6IDI7IHN0cm9rZS1kYXNoYXJyYXk6IDEsIDA7IiAvPjwvbWFya2VyPjxnIGNsYXNzPSJyb290Ij48ZyBjbGFzcz0iY2x1c3RlcnMiPjwvZz48ZyBjbGFzcz0iZWRnZVBhdGhzIj48cGF0aCBkPSJNMTIwLjkyMiw0N0wxMjUuMDg5LDQ3QzEyOS4yNTUsNDcsMTM3LjU4OSw0NywxNDguMDQyLDQ3QzE1OC40OTUsNDcsMTcxLjA2OCw0NywxNzcuMzU0LDQ3TDE4My42NDEsNDciIGlkPSJMX0FfQl8wIiBjbGFzcz0iZWRnZS10aGlja25lc3Mtbm9ybWFsIGVkZ2UtcGF0dGVybi1zb2xpZCBlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGZsb3djaGFydC1saW5rIiBzdHlsZT0iOyIgZGF0YS1lZGdlPSJ0cnVlIiBkYXRhLWV0PSJlZGdlIiBkYXRhLWlkPSJMX0FfQl8wIiBkYXRhLXBvaW50cz0iVzNzaWVDSTZNVEl3TGpreU1UZzNOU3dpZVNJNk5EZDlMSHNpZUNJNk1UUTFMamt5TVRnM05Td2llU0k2TkRkOUxIc2llQ0k2TVRnM0xqWTBNRFl5TlN3aWVTSTZORGQ5WFE9PSIgbWFya2VyLWVuZD0idXJsKCNtZXJtYWlkLTE3ODk3OTYwNTczNTlfZmxvd2NoYXJ0LXYyLXBvaW50RW5kKSIgLz48cGF0aCBkPSJNMzEyLjQyMiw0N0wzMTkuMzc1LDQ3QzMyNi4zMjgsNDcsMzQwLjIzNCw0NywzNTEuMjgzLDQ3QzM2Mi4zMzEsNDcsMzcwLjUyMSw0NywzNzQuNjE2LDQ3TDM3OC43MTEsNDciIGlkPSJMX0JfQ18wIiBjbGFzcz0iZWRnZS10aGlja25lc3Mtbm9ybWFsIGVkZ2UtcGF0dGVybi1zb2xpZCBlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGZsb3djaGFydC1saW5rIiBzdHlsZT0iOyIgZGF0YS1lZGdlPSJ0cnVlIiBkYXRhLWV0PSJlZGdlIiBkYXRhLWlkPSJMX0JfQ18wIiBkYXRhLXBvaW50cz0iVzNzaWVDSTZNekV5TGpReU1UZzNOU3dpZVNJNk5EZDlMSHNpZUNJNk16VTBMakUwTURZeU5Td2llU0k2TkRkOUxIc2llQ0k2TXpneUxqY3hNRGt6TnpVc0lua2lPalEzZlYwPSIgbWFya2VyLWVuZD0idXJsKCNtZXJtYWlkLTE3ODk3OTYwNTczNTlfZmxvd2NoYXJ0LXYyLXBvaW50RW5kKSIgLz48cGF0aCBkPSJNNTA4LjUzOSw0N0w1MTMuMzAxLDQ3QzUxOC4wNjMsNDcsNTI3LjU4Niw0Nyw1MzkuMTQ2LDQ3QzU1MC43MDYsNDcsNTY0LjMwMiw0Nyw1NzEuMSw0N0w1NzcuODk4LDQ3IiBpZD0iTF9DX0RfMCIgY2xhc3M9ImVkZ2UtdGhpY2tuZXNzLW5vcm1hbCBlZGdlLXBhdHRlcm4tc29saWQgZWRnZS10aGlja25lc3Mtbm9ybWFsIGVkZ2UtcGF0dGVybi1zb2xpZCBmbG93Y2hhcnQtbGluayIgc3R5bGU9IjsiIGRhdGEtZWRnZT0idHJ1ZSIgZGF0YS1ldD0iZWRnZSIgZGF0YS1pZD0iTF9DX0RfMCIgZGF0YS1wb2ludHM9Ilczc2llQ0k2TlRBNExqVXpPVEEyTWpVc0lua2lPalEzZlN4N0luZ2lPalV6Tnk0eE1Ea3pOelVzSW5raU9qUTNmU3g3SW5naU9qVTRNUzQ0T1RnME16YzFMQ0o1SWpvME4zMWQiIG1hcmtlci1lbmQ9InVybCgjbWVybWFpZC0xNzg5Nzk2MDU3MzU5X2Zsb3djaGFydC12Mi1wb2ludEVuZCkiIC8+PHBhdGggZD0iTTcwNi45NzcsNDdMNzE0LjQ0MSw0N0M3MjEuOTA2LDQ3LDczNi44MzYsNDcsNzQ3LjgwMSw0N0M3NTguNzY2LDQ3LDc2NS43NjYsNDcsNzY5LjI2Niw0N0w3NzIuNzY2LDQ3IiBpZD0iTF9EX0VfMCIgY2xhc3M9ImVkZ2UtdGhpY2tuZXNzLW5vcm1hbCBlZGdlLXBhdHRlcm4tc29saWQgZWRnZS10aGlja25lc3Mtbm9ybWFsIGVkZ2UtcGF0dGVybi1zb2xpZCBmbG93Y2hhcnQtbGluayIgc3R5bGU9IjsiIGRhdGEtZWRnZT0idHJ1ZSIgZGF0YS1ldD0iZWRnZSIgZGF0YS1pZD0iTF9EX0VfMCIgZGF0YS1wb2ludHM9Ilczc2llQ0k2TnpBMkxqazNOalUyTWpVc0lua2lPalEzZlN4N0luZ2lPamMxTVM0M05qVTJNalVzSW5raU9qUTNmU3g3SW5naU9qYzNOaTQzTmpVMk1qVXNJbmtpT2pRM2ZWMD0iIG1hcmtlci1lbmQ9InVybCgjbWVybWFpZC0xNzg5Nzk2MDU3MzU5X2Zsb3djaGFydC12Mi1wb2ludEVuZCkiIC8+PHBhdGggZD0iTTY0LjQ2MSwxNzVMNzguMDM4LDE3NUM5MS42MTUsMTc1LDExOC43NjgsMTc1LDEzNi41MTIsMTc1QzE1NC4yNTUsMTc1LDE2Mi41ODksMTc1LDE2Ni43NTUsMTc1TDE3MC45MjIsMTc1IiBpZD0iTF9aX0ZfMCIgY2xhc3M9ImVkZ2UtdGhpY2tuZXNzLWludmlzaWJsZSBlZGdlLXBhdHRlcm4tc29saWQiIHN0eWxlPSI7IiBkYXRhLWVkZ2U9InRydWUiIGRhdGEtZXQ9ImVkZ2UiIGRhdGEtaWQ9IkxfWl9GXzAiIGRhdGEtcG9pbnRzPSJXM3NpZUNJNk5qUXVORFl3T1RNM05Td2llU0k2TVRjMWZTeDdJbmdpT2pFME5TNDVNakU0TnpVc0lua2lPakUzTlgwc2V5SjRJam94TnpBdU9USXhPRGMxTENKNUlqb3hOelY5WFE9PSIgLz48cGF0aCBkPSJNMzI5LjE0MSwxNzVMMzMzLjMwNywxNzVDMzM3LjQ3NCwxNzUsMzQ1LjgwNywxNzUsMzUzLjQ3NCwxNzVDMzYxLjE0MSwxNzUsMzY4LjE0MSwxNzUsMzcxLjY0MSwxNzVMMzc1LjE0MSwxNzUiIGlkPSJMX0ZfR18wIiBjbGFzcz0iZWRnZS10aGlja25lc3Mtbm9ybWFsIGVkZ2UtcGF0dGVybi1zb2xpZCBlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGZsb3djaGFydC1saW5rIiBzdHlsZT0iOyIgZGF0YS1lZGdlPSJ0cnVlIiBkYXRhLWV0PSJlZGdlIiBkYXRhLWlkPSJMX0ZfR18wIiBkYXRhLXBvaW50cz0iVzNzaWVDSTZNekk1TGpFME1EWXlOU3dpZVNJNk1UYzFmU3g3SW5naU9qTTFOQzR4TkRBMk1qVXNJbmtpT2pFM05YMHNleUo0SWpvek56a3VNVFF3TmpJMUxDSjVJam94TnpWOVhRPT0iIG1hcmtlci1lbmQ9InVybCgjbWVybWFpZC0xNzg5Nzk2MDU3MzU5X2Zsb3djaGFydC12Mi1wb2ludEVuZCkiIC8+PHBhdGggZD0iTTUxMi4xMDksMTc1TDUxNi4yNzYsMTc1QzUyMC40NDMsMTc1LDUyOC43NzYsMTc1LDUzNi40NDMsMTc1QzU0NC4xMDksMTc1LDU1MS4xMDksMTc1LDU1NC42MDksMTc1TDU1OC4xMDksMTc1IiBpZD0iTF9HX0hfMCIgY2xhc3M9ImVkZ2UtdGhpY2tuZXNzLW5vcm1hbCBlZGdlLXBhdHRlcm4tc29saWQgZWRnZS10aGlja25lc3Mtbm9ybWFsIGVkZ2UtcGF0dGVybi1zb2xpZCBmbG93Y2hhcnQtbGluayIgc3R5bGU9IjsiIGRhdGEtZWRnZT0idHJ1ZSIgZGF0YS1ldD0iZWRnZSIgZGF0YS1pZD0iTF9HX0hfMCIgZGF0YS1wb2ludHM9Ilczc2llQ0k2TlRFeUxqRXdPVE0zTlN3aWVTSTZNVGMxZlN4N0luZ2lPalV6Tnk0eE1Ea3pOelVzSW5raU9qRTNOWDBzZXlKNElqbzFOakl1TVRBNU16YzFMQ0o1SWpveE56VjlYUT09IiBtYXJrZXItZW5kPSJ1cmwoI21lcm1haWQtMTc4OTc5NjA1NzM1OV9mbG93Y2hhcnQtdjItcG9pbnRFbmQpIiAvPjwvZz48ZyBjbGFzcz0iZWRnZUxhYmVscyI+PGcgY2xhc3M9ImVkZ2VMYWJlbCI+PGcgY2xhc3M9ImxhYmVsIiBkYXRhLWlkPSJMX0FfQl8wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgwLCAwKSI+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjAiIGhlaWdodD0iMCI+PGRpdiBjbGFzcz0ibGFiZWxCa2ciIGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHA+PHNwYW4gY2xhc3M9ImVkZ2VMYWJlbCI+PC9zcGFuPjwvcD4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjxnIGNsYXNzPSJlZGdlTGFiZWwiPjxnIGNsYXNzPSJsYWJlbCIgZGF0YS1pZD0iTF9CX0NfMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMCwgMCkiPjxmb3JlaWdub2JqZWN0IHdpZHRoPSIwIiBoZWlnaHQ9IjAiPjxkaXYgY2xhc3M9ImxhYmVsQmtnIiBkYXRhLXhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5L3hodG1sIiBzdHlsZT0iZGlzcGxheTogdGFibGUtY2VsbDsgd2hpdGUtc3BhY2U6IG5vd3JhcDsgbGluZS1oZWlnaHQ6IDEuNTsgbWF4LXdpZHRoOiAyMDBweDsgdGV4dC1hbGlnbjogY2VudGVyOyI+CjxwPjxzcGFuIGNsYXNzPSJlZGdlTGFiZWwiPjwvc3Bhbj48L3A+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48ZyBjbGFzcz0iZWRnZUxhYmVsIj48ZyBjbGFzcz0ibGFiZWwiIGRhdGEtaWQ9IkxfQ19EXzAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDAsIDApIj48Zm9yZWlnbm9iamVjdCB3aWR0aD0iMCIgaGVpZ2h0PSIwIj48ZGl2IGNsYXNzPSJsYWJlbEJrZyIgZGF0YS14bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IHRhYmxlLWNlbGw7IHdoaXRlLXNwYWNlOiBub3dyYXA7IGxpbmUtaGVpZ2h0OiAxLjU7IG1heC13aWR0aDogMjAwcHg7IHRleHQtYWxpZ246IGNlbnRlcjsiPgo8cD48c3BhbiBjbGFzcz0iZWRnZUxhYmVsIj48L3NwYW4+PC9wPgo8L2Rpdj4KPC9mb3JlaWdub2JqZWN0PjwvZz48L2c+PGcgY2xhc3M9ImVkZ2VMYWJlbCI+PGcgY2xhc3M9ImxhYmVsIiBkYXRhLWlkPSJMX0RfRV8wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgwLCAwKSI+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjAiIGhlaWdodD0iMCI+PGRpdiBjbGFzcz0ibGFiZWxCa2ciIGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHA+PHNwYW4gY2xhc3M9ImVkZ2VMYWJlbCI+PC9zcGFuPjwvcD4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjxnIGNsYXNzPSJlZGdlTGFiZWwiPjxnIGNsYXNzPSJsYWJlbCIgZGF0YS1pZD0iTF9aX0ZfMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMCwgMCkiPjxmb3JlaWdub2JqZWN0IHdpZHRoPSIwIiBoZWlnaHQ9IjAiPjxkaXYgY2xhc3M9ImxhYmVsQmtnIiBkYXRhLXhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5L3hodG1sIiBzdHlsZT0iZGlzcGxheTogdGFibGUtY2VsbDsgd2hpdGUtc3BhY2U6IG5vd3JhcDsgbGluZS1oZWlnaHQ6IDEuNTsgbWF4LXdpZHRoOiAyMDBweDsgdGV4dC1hbGlnbjogY2VudGVyOyI+CjxwPjxzcGFuIGNsYXNzPSJlZGdlTGFiZWwiPjwvc3Bhbj48L3A+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48ZyBjbGFzcz0iZWRnZUxhYmVsIj48ZyBjbGFzcz0ibGFiZWwiIGRhdGEtaWQ9IkxfRl9HXzAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDAsIDApIj48Zm9yZWlnbm9iamVjdCB3aWR0aD0iMCIgaGVpZ2h0PSIwIj48ZGl2IGNsYXNzPSJsYWJlbEJrZyIgZGF0YS14bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IHRhYmxlLWNlbGw7IHdoaXRlLXNwYWNlOiBub3dyYXA7IGxpbmUtaGVpZ2h0OiAxLjU7IG1heC13aWR0aDogMjAwcHg7IHRleHQtYWxpZ246IGNlbnRlcjsiPgo8cD48c3BhbiBjbGFzcz0iZWRnZUxhYmVsIj48L3NwYW4+PC9wPgo8L2Rpdj4KPC9mb3JlaWdub2JqZWN0PjwvZz48L2c+PGcgY2xhc3M9ImVkZ2VMYWJlbCI+PGcgY2xhc3M9ImxhYmVsIiBkYXRhLWlkPSJMX0dfSF8wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgwLCAwKSI+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjAiIGhlaWdodD0iMCI+PGRpdiBjbGFzcz0ibGFiZWxCa2ciIGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHA+PHNwYW4gY2xhc3M9ImVkZ2VMYWJlbCI+PC9zcGFuPjwvcD4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvZz48ZyBjbGFzcz0ibm9kZXMiPjxhIGhyZWY9Ii4uL2RlYyIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUEtMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNjQuNDYwOTM3NSwgNDcpIj48cmVjdCBjbGFzcz0iYmFzaWMgbGFiZWwtY29udGFpbmVyIiBzdHlsZSB4PSItNTYuNDYwOTM3NSIgeT0iLTM5IiB3aWR0aD0iMTEyLjkyMTg3NSIgaGVpZ2h0PSI3OCIgLz48ZyBjbGFzcz0ibGFiZWwiIHN0eWxlIHRyYW5zZm9ybT0idHJhbnNsYXRlKC0yNi40NjA5Mzc1LCAtMjQpIj48cmVjdCAvPjxmb3JlaWdub2JqZWN0IHdpZHRoPSI1Mi45MjE4NzUiIGhlaWdodD0iNDgiPjxkaXYgZGF0YS14bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IHRhYmxlLWNlbGw7IHdoaXRlLXNwYWNlOiBub3dyYXA7IGxpbmUtaGVpZ2h0OiAxLjU7IG1heC13aWR0aDogMjAwcHg7IHRleHQtYWxpZ246IGNlbnRlcjsiPgo8c3BhbiBjbGFzcz0ibm9kZUxhYmVsIj4KPHA+CkRlYwo8L3A+CjxwPjwvcD48L3NwYW4+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48L2E+PGEgaHJlZj0iLi4vZGVjL2RhdGUiIGNsYXNzPSJkZWNuYXYtbGluayBuby1leHRlcm5hbCI+PGcgY2xhc3M9Im5vZGUgZGVmYXVsdCIgaWQ9ImZsb3djaGFydC1CLTEiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI1MC4wMzEyNSwgNDcpIj48cmVjdCBjbGFzcz0iYmFzaWMgbGFiZWwtY29udGFpbmVyIiBzdHlsZSB4PSItNjIuMzkwNjI1IiB5PSItMzkiIHdpZHRoPSIxMjQuNzgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuMzkwNjI1LCAtMjQpIj48cmVjdCAvPjxmb3JlaWdub2JqZWN0IHdpZHRoPSI2NC43ODEyNSIgaGVpZ2h0PSI0OCI+PGRpdiBkYXRhLXhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5L3hodG1sIiBzdHlsZT0iZGlzcGxheTogdGFibGUtY2VsbDsgd2hpdGUtc3BhY2U6IG5vd3JhcDsgbGluZS1oZWlnaHQ6IDEuNTsgbWF4LXdpZHRoOiAyMDBweDsgdGV4dC1hbGlnbjogY2VudGVyOyI+CjxzcGFuIGNsYXNzPSJub2RlTGFiZWwiPgo8cD4KZGF0ZQo8L3A+CjxwPjwvcD48L3NwYW4+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48L2E+PGEgaHJlZj0iLi4vZGVjL3RpbWUiIGNsYXNzPSJkZWNuYXYtbGluayBuby1leHRlcm5hbCI+PGcgY2xhc3M9Im5vZGUgZGVmYXVsdCIgaWQ9ImZsb3djaGFydC1DLTIiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDQ0NS42MjUsIDQ3KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTYyLjkxNDA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNS44MjgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuOTE0MDYyNSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNjUuODI4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgp0aW1lCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48YSBocmVmPSIuLi9kZWMvc25hcCIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUQtMyIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNjQ0LjQzNzUsIDQ3KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTYyLjUzOTA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNS4wNzgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuNTM5MDYyNSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNjUuMDc4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgpzbmFwCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48YSBocmVmPSIuLi9kZWMvc3BhbiIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUUtNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoODM5LjMwNDY4NzUsIDQ3KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTYyLjUzOTA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNS4wNzgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuNTM5MDYyNSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNjUuMDc4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgpzcGFuCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IGVtcHR5IiBpZD0iZmxvd2NoYXJ0LVotNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNjQuNDYwOTM3NSwgMTc1KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGU9IndpZHRoOjBweCAhaW1wb3J0YW50IiB4PSItMzAiIHk9Ii0xNSIgd2lkdGg9IjYwIiBoZWlnaHQ9IjMwIiAvPjxnIGNsYXNzPSJsYWJlbCIgc3R5bGUgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMCwgMCkiPjxyZWN0IC8+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjAiIGhlaWdodD0iMCI+PGRpdiBkYXRhLXhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5L3hodG1sIiBzdHlsZT0iZGlzcGxheTogdGFibGUtY2VsbDsgd2hpdGUtc3BhY2U6IG5vd3JhcDsgbGluZS1oZWlnaHQ6IDEuNTsgbWF4LXdpZHRoOiAyMDBweDsgdGV4dC1hbGlnbjogY2VudGVyOyI+CjxwPjxzcGFuIGNsYXNzPSJub2RlTGFiZWwiPjwvc3Bhbj48L3A+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48YSBocmVmPSIuLi9xdWFydG8iIGNsYXNzPSJkZWNuYXYtbGluayBuby1leHRlcm5hbCI+PGcgY2xhc3M9Im5vZGUgZGVmYXVsdCIgaWQ9ImZsb3djaGFydC1GLTYiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI1MC4wMzEyNSwgMTc1KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTc5LjEwOTM3NSIgeT0iLTM5IiB3aWR0aD0iMTU4LjIxODc1IiBoZWlnaHQ9Ijc4IiAvPjxnIGNsYXNzPSJsYWJlbCIgc3R5bGUgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTQ5LjEwOTM3NSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iOTguMjE4NzUiIGhlaWdodD0iNDgiPjxkaXYgZGF0YS14bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IHRhYmxlLWNlbGw7IHdoaXRlLXNwYWNlOiBub3dyYXA7IGxpbmUtaGVpZ2h0OiAxLjU7IG1heC13aWR0aDogMjAwcHg7IHRleHQtYWxpZ246IGNlbnRlcjsiPgo8c3BhbiBjbGFzcz0ibm9kZUxhYmVsIj4KPHA+ClF1YXJ0bwo8L3A+CjxwPjwvcD48L3NwYW4+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48L2E+PGEgaHJlZj0iLi4vcXVhcnRvL2ZpbHRlciIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUctNyIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNDQ1LjYyNSwgMTc1KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTY2LjQ4NDM3NSIgeT0iLTM5IiB3aWR0aD0iMTMyLjk2ODc1IiBoZWlnaHQ9Ijc4IiAvPjxnIGNsYXNzPSJsYWJlbCIgc3R5bGUgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTM2LjQ4NDM3NSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNzIuOTY4NzUiIGhlaWdodD0iNDgiPjxkaXYgZGF0YS14bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IHRhYmxlLWNlbGw7IHdoaXRlLXNwYWNlOiBub3dyYXA7IGxpbmUtaGVpZ2h0OiAxLjU7IG1heC13aWR0aDogMjAwcHg7IHRleHQtYWxpZ246IGNlbnRlcjsiPgo8c3BhbiBjbGFzcz0ibm9kZUxhYmVsIj4KPHA+CmZpbHRlcgo8L3A+CjxwPjwvcD48L3NwYW4+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48L2E+PGEgaHJlZj0iLi4vcXVhcnRvL2luY2x1ZGUiIGNsYXNzPSJkZWNuYXYtbGluayBuby1leHRlcm5hbCI+PGcgY2xhc3M9Im5vZGUgZGVmYXVsdCIgaWQ9ImZsb3djaGFydC1ILTgiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDY0NC40Mzc1LCAxNzUpIj48cmVjdCBjbGFzcz0iYmFzaWMgbGFiZWwtY29udGFpbmVyIiBzdHlsZSB4PSItODIuMzI4MTI1IiB5PSItMzkiIHdpZHRoPSIxNjQuNjU2MjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtNTIuMzI4MTI1LCAtMjQpIj48cmVjdCAvPjxmb3JlaWdub2JqZWN0IHdpZHRoPSIxMDQuNjU2MjUiIGhlaWdodD0iNDgiPjxkaXYgZGF0YS14bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IHRhYmxlLWNlbGw7IHdoaXRlLXNwYWNlOiBub3dyYXA7IGxpbmUtaGVpZ2h0OiAxLjU7IG1heC13aWR0aDogMjAwcHg7IHRleHQtYWxpZ246IGNlbnRlcjsiPgo8c3BhbiBjbGFzcz0ibm9kZUxhYmVsIj4KPHA+CmluY2x1ZGUKPC9wPgo8cD48L3A+PC9zcGFuPgo8L2Rpdj4KPC9mb3JlaWdub2JqZWN0PjwvZz48L2c+PC9hPjwvZz48L2c+PC9nPjwvc3ZnPg==)

#### Cite

Of the [bibliography file](https://quarto.org/docs/authoring/citations#bibliography-files) [formats](https://pandoc.org/MANUAL.html#specifying-bibliographic-data) supported by [Quarto](https://quarto.org), I recommend [yaml](https://en.wikipedia.org/wiki/YAML#:~:text=a%20human%2Dreadable%20data%20serialization%20language). The yaml bibliography file shown below contains [bibliographic records](https://en.wikipedia.org/wiki/Bibliographic_record#:~:text=contains%20the%20data%20elements%20necessary%20to%20help%20users%20identify%20and%20retrieve%20that%20resource) ([metadata](https://en.wikipedia.org/wiki/Metadata#:~:text=the%20title%2C%20author%2C%20and%20publication%20date%20of%20a%20book%20are%20metadata%20about%20the%20book)) about the article you are currently reading and the article entitled [`chrono`-Compatible Low-Level Date Algorithms](https://howardhinnant.github.io/date_algorithms) in which [Howard Hinnant](https://howardhinnant.github.io) ([2021+185](#ref-hinnant2021date)) describes the algorithms underlying Dec dates.

``` yml
references:
- id: hinnant2021date
  author:
    - family: Hinnant
      given: Howard
  title: [<code>chrono</code>]{.nocase}-Compatible Low-Level Date Algorithms
  url: https://howardhinnant.github.io/date_algorithms
  issued:
    literal: 2021+185
- id: laptev2026dec
  author:
    - family: Laptev
      given: Martin
  title: Dec Measurement System
  url: https://maptv.github.io/dec
  issued:
    literal: 2026+295
```

Quarto configuration files, such as `_quarto.yml` and `_metadata.yml`, are written in yaml. Quarto input files, including Quarto markdown, [Jupyter](https://jupyter.org) notebook, [markdown](https://quarto.org/docs/authoring/markdown-basics), and specially formatted [script files](https://quarto.org/docs/computations/render-scripts), can start with a [yaml header](https://quarto.org/docs/authoring/front-matter.html). Therefore, we could put the metadata above directly into a Quarto configuration or input file rather than into a bibliography file.

As an alternative to yaml, I suggest the [BibTeX](https://en.wikipedia.org/wiki/BibTeX#:~:text=a%20bibliographic%20flat%2Dfile%20database%20file%20format) format. The BibTeX bibliography file below can be used by Quarto equally as well as the yaml bibliography file above. Regardless of the bibliography file format we choose, Quarto configuration and input files require that we store the [path](https://en.wikipedia.org/wiki/Path_(computing)#:~:text=a%20string%20that%20uniquely%20identifies%20an%20item%20in%20a%20hierarchical%20file%20system) to our bibliography file, or our list of bibliography file paths, in yaml format.

``` bib
@misc{hinnant2021date,
  author = "Howard Hinnant",
  title = "\texttt{chrono}-Compatible Low-Level Date Algorithms",
  url = "https://howardhinnant.github.io/date_algorithms",
  year = 2021+185
}
@misc{laptev2026dec,
  author = "Martin Laptev",
  title = "Dec Measurement System",
  url = "https://maptv.github.io/dec",
  year = 2026+295
}
```

In addition to storing metadata in a bibliography file, we can keep instructions regarding how to style citations and references in a [Citation Style Language](https://quarto.org/docs/authoring/citations#sec-citations-style) (csl) file. If we do not provide a csl file, Quarto will follow the [Chicago Manual of Style](https://chicagomanualofstyle.org) when processing parenthetical citations: ([Hinnant 2021+185](#ref-hinnant2021date)), narrative citations: ([2021+185](#ref-hinnant2021date)), and references:

[Hinnant, Howard](https://howardhinnant.github.io). 2021+185. *`chrono`-Compatible Low-Level Date Algorithms*. <https://howardhinnant.github.io/date_algorithms.html>.

When provided with [`nature.csl`](https://github.com/citation-style-language/styles/blob/master/nature.csl), [`american-medical-association.csl`](https://github.com/citation-style-language/styles/blob/master/american-medical-association.csl), or a similar csl file, Quarto will produce superscript numeric citations, which look just like Quarto [footnotes](https://quarto.org/docs/authoring/markdown-basics#footnotes): [^5]. Unlike Quarto citations, Quarto footnotes do not require any additional files or configuration. A Quarto output file can have both a [Footnotes](#footnotes) and [References](#refs) section.

#### Observable notebooks

In alphabetical order below, you will find a list of the [Observable](https://observablehq.com) [computational notebooks](https://en.wikipedia.org/wiki/Notebook_interface#:~:text=a%20virtual%20notebook%20environment%20used%20for%20literate%20programming) that inspired many of the visualizations above and therefore deserve their own section before the [references](#refs) and [footnotes](#footnotes) further below. On the [Observable website](https://observablehq.com), you can [search](https://observablehq.com/search) for other Observable notebooks, read the [blog](https://observablehq.com/blog), or watch [webinars](https://observablehq.com/resource-center#webinars) and [other videos](https://observablehq.com/resource-center#videos).

0.  [Armstrong, Zan](https://observablehq.com/@zanarmstrong). 2023+057. *Text color annotations in markdown*. <https://observablehq.com/@observablehq/text-color-annotations-in-markdown>.
1.  [Bostock, Mike](https://observablehq.com/@mbostock). 2020+335. *Time Zones*. <https://observablehq.com/@mbostock/time-zones>.
2.  [Bostock, Mike](https://observablehq.com/@mbostock). 2022+037. *Solar Terminator*. <https://observablehq.com/@d3/solar-terminator>.
3.  [Bostock, Mike](https://observablehq.com/@mbostock). 2023+314. *Input: Table*. <https://observablehq.com/@observablehq/input-table>.
4.  [Edwards, Paul](https://observablehq.com/@pjedwards). 2022+171. *Compass Rose as legend with colors*. <https://observablehq.com/@pjedwards/compass-rose-as-legend-with-colors>.
5.  [Freedman, Dylan](https://observablehq.com/@freedmand). 2017+345. *Sounds*. <https://observablehq.com/@freedmand/sounds>.
6.  [Gordon, Marcus A.](https://observablehq.com/@magfoto). 2018+288. *Wavelengths and Spectral Colours*. <https://observablehq.com/@magfoto/wavelengths-and-spectral-colours>.
7.  [Harmath, Dénes](https://observablehq.com/user/@thsoft). 2018+104. *ABC*. <https://observablehq.com/@thsoft/abc>.
8.  [Johnson, Ian](https://observablehq.com/@enjalot). 2021+121. *Draggable World Map Coordinates Input*. <https://observablehq.com/@enjalot/draggable-world-map-coordinates-input>.
9.  [Lim, Maddie](https://observablehq.com/@maddievision). 2018+330. *Enneagram*. <https://observablehq.com/@maddievision/enneagram>.
10. [Paavanb](https://observablehq.com/@paavanb). 2024+006. *Progressive Color Picker*. <https://observablehq.com/@paavanb/progressive-color-picker>.
11. [Patel, Amit](https://observablehq.com/@redblobgames). 2021+290. *Compass Rose*. <https://observablehq.com/@redblobgames/compass-rose>.
12. [Pettiross, Jeff](https://observablehq.com/@pettiross). 2024+140. *Categorical color scheme test tool*. <https://observablehq.com/@observablehq/categorical-palette-tool>.
13. [Rieder, Lukas](https://observablehq.com/@lukasrieder). 2023+032. *Editable table*. <https://observablehq.com/@parlant/editable-table>.
14. [Rivière, Philippe](https://observablehq.com/@fil). 2022+259. *Add a class to an observable input*. <https://observablehq.com/@recifs/add-a-class-to-an-observable-input--support>.
15. [Rivière, Philippe](https://observablehq.com/@fil). 2023+330. *D3 Projections*. <https://observablehq.com/@fil/d3-projections>.
16. [Winkler, Elliot](https://observablehq.com/@mcmire). 2019+070. *Illustrating harmony with the harmonic series*. <https://observablehq.com/@mcmire/illustrating-harmony-with-the-harmonic-series>.
17. [Yamahata, Christophe](https://observablehq.com/@christophe-yamahata). 2022+119. *Great circle: shortest distance between two locations on Earth 🌏*. <https://observablehq.com/@christophe-yamahata/great-circle-shortest-distance-between-two-locations-on-ea>.

#### Glossary

- [au](#astronomicalunit): astronomical unit, the average distance between the Sun and the Earth, 3.74 Mo, 149597870700 SI meters
- [b](#beat): beat, a liliday (l🝰), 10⁻⁵ day, 864 SI milliseconds, 10⁵ beats in a day, 10 beats in an alpiday, named after heart and musical beats; b is not a unit prefix; the 10⁻⁵ prefix is lili (l) and a lil (ł) is 10⁻⁵ turns
  - [mb](#milibeat): milibeat, a thousandth of a beat, 10⁻⁸ day, 864 SI microseconds
- [bpc](#beatpercentiday): a musical or heart beat per centiday, a tenth of a beat per miliday, 0.0♄ beats per minute (bp′), 100 beats per day
- [bpm](#beatpermiliday): a musical or heart beat per miliday, ten beats per centiday, 0.♄ beats per minute (bp′), 1000 beats per day
- [BMI](#bodymassindex): body mass index, measured in magnagrains (Mg) of body mass divided by height in zem squared (Mg/z²)
- B: bimester, two lunar months, 59 or 60 days, a sixth of a lunar year; uppercase like other groups of days; B is not a unit prefix; the 10⁵ prefix is lakha (L) and a lakh (Ł) is 10⁵ turns
- [b6](#base6): base6, senary, 6 digits written as counting rods: 𝍠 𝍮 𝍯 𝍰 𝍱 𝍭; the number of horizontal strokes is the value of the digit; the first digit of a minute or second counts tens of minutes or seconds
- [b9](#base9): base9, nonary, 9 digits written as the astronomical symbols of the Sun and the eight planets in our solar system: ☉ ☿ ♀ ♁ ♂ ♃ ♄ ♅ ♆; a b9 digit after the miliday digit in a to🝰 counts tens of seconds
- [b10](#base10): base10, decimal, the digits 0 to 9
- [b24](#base24): base24, 24 digits written as the lowercase Greek letters α to ω; counts sid after a number of seconds or semuncia after a UTC offset
- [b25](#base25): base25, pentavigesimal, 25 digits written as Ogham letters; zero-based digits run from either the Ogham space mark ( ) for 0 to Ifin (ᚘ) for 24 or through Beith (ᚁ) for 1 to Eamhancholl (ᚙ) for 25; counts hours
- [calorie](#gravcalorie): calorie, 4 joules, 16 Gez, the energy needed to lift a liter or quart (16 eggs) of water 1 zem, about 4.02 SI joules, the heat that warms 15 grains of water by 1 °C at about 17 °C
- [Calorie](#foodcalorie): the energy unit on food labels, 1000 calories, 4000 joules 16000 Gez; 1 calorie is 4 joules or 16 Gez
- [candela](#deccandela): candela, a unit of luminous intensity, the brightness of a light source in one direction, 1 lumen per steradian, the same as an SI candela, roughly the brightness of a candle
  - [lumen](#declumen): lumen, a unit of visible light, 1 candela times 1 steradian, the same as an SI lumen; 1 watt of green light with a frequency of 540 trillion SI hertz is about 714.4 lumens; 1 lumen per square zem is exactly 6.25 SI lux
- [o](#orth): orth, short for orthodrome (o), 𝜏*r*, a full circle; a lowercase o looks like a circle, and an orthodrome, from Greek ὀρθός (orthós, straight) and δρόμος (drómos, course), is the straightest course around the Earth, a great circle; 10⁵ Mz, 40000 kilometers, nearly the circumference of the Earth, roughly the product of 𝜏 and the radius of the Earth, approximately the dividend of the surface area and the diameter of the Earth
  - [No](#nonaorth): nonaorth, 10⁹ orth
  - [Mo](#magnaorth): magnaorth, 10³ orth, 10⁸ Mz
  - [mo](#miliorth): miliorth, *m*𝜏*r*, a thousandth of an orth, 100 Mz, 40 kilometers
  - [mo²](#squaremiliorth): square miliorth, 10000 square Mz, 625 square miles, 1600 square SI kilometers
  - [ho](#hauhiorth): hauhiorth, 10⁻⁶ orth, *h*𝜏*r*, 100 zem, 40 meters
  - [no](#naniorth): naniorth, 10⁻⁹ orth, *n*𝜏*r*, 100 mz, 1 dz, 4 centimeters
  - [no³](#cubicnaniorth): cubic naniorth, *n*𝜏*r*³, 1 dz³
- [🝰](#day): day, a tenth of a xún, a seventh of a week, a fifth of a pentaday, 10 d🝰, 24 semuncia, 25 hours, 100 centidays, 1000 milidays, 1440 bem, 1500 minutes, 10⁴ alpidays, 86400 SI seconds, 90000 seconds, 10⁵ beats; 🝰 is the alchemical symbol for day-night (U+1F770)
  - [🝰oX](#dayofxun): day of xún
  - [🝰oP](#dayofpentaday): day of pentaday
  - [🝰o🝱](#dayofmonth): day of month
  - 🝰o🝱_(♀): Decyther day of month, 0 to 28 in Venusian short months or 0 to 29 in Venusian long months
  - [🝰oW](#dayofweek): day of week
  - [🝰oy](#dayofyear): day of year, X \* 10 + 🝰oX; typed doy, which is an acronym, not a prefix and a unit: two letters are a prefix and a unit (dz, Mg), and three are usually an acronym (doy, tod, tzo); the deciday of year is d🝰oy
    - [dst](#daylightsavingtime): daylight saving time
    - [did](#dstinitdoy): dst initiation 🝰oy, the last 🝰oy before dst
    - [ded](#dstexpdoy): dst expiration 🝰oy, the first 🝰oy after dst
  - [pi🝰](#positiveintegerdoy): positive integer day of year, days elapsed since the beginning of the year, 0 to 364 or 365
  - [ni🝰](#negativeintegerdoy): negative integer day of year, pi🝰 − syl, -365 or -366 to -1, the negative of the days left in the year
  - [mi🝰](#mixedintegerdoy): mixed integer day of year, an ni🝰 rewritten with negative leading digits (marked by a vinculum) and a positive last digit or two
  - [🝰oe](#dayofera): day of era, days since the Dec epoch
  - [eda](#epochaldayaggregate): epochal day aggregate, 🝰oe + to🝰, days since the Dec epoch including the time of day
  - [edd](#edadifferencedifference): eda difference difference, an eda minus a difference, used to recover the year and ada of a past event
  - [ada](#annualdayaggregate): annual day aggregate, 🝰oy + to🝰
  - [pia](#positiveintervalada): positive interval ada, the time since the start of the current year, equal to the ada
  - [nia](#negativeintervalada): negative interval ada, pia − syl, the negative of the time until the start of the next year
  - [🝰oQ](#dayofquadricentennial): day of quadricentennial, days since the start of the current Gregorian quadricentennial, 0 to 146096
  - [🝰oh_(♀)](#dayofhexadecimester): Decyther day of hexadecimester, days since the start of the current 467-day Decyther hexadecimester, 🝰oe −⌊ 467, 0 to 466
  - [🝰oS](#dayofseason): day of season, 🝰oy −⌊ 100, the percent of a season that has elapsed
  - [🝰oB](#dayofbimester): day of bimester, 0 to 58 in common bimesters or 0 to 59 in leap bimesters
  - 🝰oB_(♀): Decyther day of bimester, 0 to 57 in antes and the post of Q_(♀)oh_(♀) 2 or 0 to 58 in the other posts
  - [🝰oﾵ](#dayoftricennium): day of tricennium, days since the start of the current 30-year lunar cycle, 0 to 10630
  - [🝰oq_(♀)](#dayofquadrimester): Decyther day of quadrimester, days since the beginning of a Decyther quadrimester, 0 to 115 or 116
  - [boq_(♀)](#beginningofquadrimester): beginning of quadrimester, the pi🝰 of 🝰oq_(♀) 0, pi🝰 − 🝰oq_(♀)
  - [q_(♀)oh_(♀)](#quadrimesterofhexadecimester): quadrimester of hexadecimester, zero-based index of a Decyther quadrimester, 0 to 3
  - [boB](#beginningofbimester): beginning of bimester, the pi🝰 of 🝰oB 0, pi🝰 − 🝰oB
  - [bo🝱](#beginningofmonth): beginning of month, the pi🝰 of the day before the first day of the month, pi🝰 − 🝰o🝱
  - [🝱oh_(♀)](#monthofhexadecimester): Decyther month of hexadecimester, zero-based index of a Venusian month, 0 to 15
  - [boW](#beginningofweek): beginning of week, the pi🝰 of 🝰oW 0, pi🝰 − 🝰oW
  - [boy](#beginningofyear): beginning of year, midnight at the start of Day 0
  - [boe](#beginningofera): beginning of era, midnight at the start of Day 0 of Year 0
  - [boh](#beginningofhexadecimester): beginning of hexadecimester, the start of 🝰oh_(♀) 0 and of the first ante in a Decyther hexadecimester
  - [eoy](#endofyear): end of year, midnight at the end of Day 364 or 365; counting from the boy, also the number 365 or 366, the same as the syl
  - [JDN](#Juliandaynumber): Julian day number, days since the start of the Julian period; increments at noon UTC
  - [lid](#lunarintercalationdifference): lunar intercalation difference, a lunar ni🝰 that only resets after lunar leap years, -1063 to -1
  - [ved](#venusianextracalationdifference): Venusian extracalation difference, days until the end of 🝰oh_(♀) 349, the last day of the one-day-shorter Q_(♀)oh_(♀) 2, Bimester 5, and 🝱oh_(♀) 11, (🝰oh_(♀) + 117) −⌊ 467 − 467, -467 to -1
  - [mud](#misalignedunitdifference): misaligned unit difference, pi🝰 − 🝰o🝱 − 🝰oW
  - [D🝰](#dekaday): dekaday, dek for short, 10 days as a duration, from deka, like δέκα (déka), Greek for ten; the xún (X) is a group of ten days in the calendar
  - [d🝰](#deciday): deciday, 10⁻¹ day, a tenth of a day, 2.4 semuncia, 2.5 hours, 144 bem, 150 minutes
  - [c🝰](#centiday): centiday, a hundredth of a day, 0.24 semuncia, 0.25 hours, 14.4 bem, 15 minutes
  - [m🝰](#miliday): miliday, a thousandth of a day, 1.44 bem, 1.5 minutes, 90 seconds
  - [a🝰](#alpiday): alpiday, 10⁻⁴ day, 10 beats, 8640 SI milliseconds
  - [l🝰](#liliday): liliday, 10⁻⁵ day, a beat (b), 864 SI milliseconds
  - [h🝰](#hauhiday): hauhiday, 10⁻⁶ day, 86.4 SI milliseconds
  - [n🝰](#naniday): naniday, 10⁻⁹ day, 86.4 SI microseconds
- [decibel](#tenthbel): decibel, a tenth of a bel, a ratio of 10^(0.1) or about 1.26 between two intensities, the same in Dec and SI; the loudness of a sound is described in decibels above the faintest sound that people can hear; it has no symbol, because B is the bimester and dB would read as a tenth of a bimester
- [Dec](#decmeasurementsystem): a measurement system; pronounced like the short name for a deciturn (đ): det͡s in IPA or дэц in Cyrillic
- [°](#degree): degree, 1/360 turns, 𝜋/180 or 𝜏/360 radians
  - [c°](#compassdegree): compass degree
  - [g°](#greenwichdegrees): Greenwich degree, a longitude in degrees East (positive) or West (negative) of the Greenwich meridian, -180 to 180
  - [h°](#huedegree): hue degree
  - [°C](#degreecelsius): degree Celsius, the unit of temperature on the Celsius scale
- [e](#egg): egg, the weight or volume of 1 dz³ of water, 1000 grains or drops, 2 ounces, 64 SI grams or SI milliliters, a sixteenth of a quart
  - tablespoon: tablespoon, half an ounce, 250 grains or drops, 16 SI grams or SI milliliters
  - cup: cup, 4 eggs, 8 ounces, 4000 grains or drops, 256 SI grams or SI milliliters
  - pound: pound, 16 ounces of mass, 8000 grains, half the weight of a liter of water, 512 SI grams; with the pint, the only pair of units that separates mass from volume
  - pint: pint, 16 ounces of volume, 8000 drops, half a quart, 512 SI milliliters; the volume counterpart of the pound
  - quart: quart, also called a liter or a magnatad (1000 tads), 2 pounds or pints, 4 cups, 16 eggs, 32 ounces, 64 tablespoons, 16000 grains or drops, 1024 SI grams or SI milliliters; the three names are synonyms, like grain and drop
  - [liter](#decliter): liter, 1 quart, 4 cups, 16 eggs, 16000 drops, 1000 tads, 1.024 SI liters; redefined so that it is a whole number of cups and eggs
  - gallon: gallon, 4 quarts, 64 eggs, 64000 grains or drops, 4096 SI grams or SI milliliters
- [eot](#equationoftime): equation of time, ast − mst as a function of toy, about -9.8 to 11.4 milidays
- [g](#gutta): drop (gutta in Latin) or grain (granum in Latin), 64 SI microliters or 64 SI milligrams
  - [⚖︎](#massscales): scales (U+2696, followed by VS15 for text presentation), a mark for mass where a number of grains could also be read as a volume, as in ⚖︎: 500 g; the counterpart of the cube 🟶, which marks a volume
  - [🟶](#volumecube): cube (U+1F7F6, transparent cube, new in Unicode 18), a mark for volume where a number of drops could also be read as a mass, as in 🟶: 500 g; the counterpart of the scales ⚖︎, which mark a mass; dividing ⚖︎ by 🟶 gives the density; a volume can also be written in cz³, as in 500 cz³
  - smidgen: smidgen, 2 grains or drops, a thirty-second of a teaspoon, 0.128 SI grams or SI milliliters
  - pinch: pinch, 4 grains or drops, a sixteenth of a teaspoon, 0.256 SI grams or SI milliliters
  - dash: dash, 8 grains or drops, an eighth of a teaspoon, 0.512 SI grams or SI milliliters
  - tad: tad, 16 grains or drops, a quarter teaspoon, 1 gram of mass, a thousandth of a quart (a magnatad is a quart), 1.024 SI grams or SI milliliters
  - [gram](#decgram): gram, 1 tad, 16 grains, the weight of a thousandth of a liter of water, 1.024 SI grams; it has no symbol, because g is the grain or drop
  - barspoon: barspoon, 32 grains or drops, half a teaspoon, 2.048 SI grams or SI milliliters
  - teaspoon: teaspoon, 64 grains or drops, the weight or volume of (4 cz)³ of water, 4.096 SI grams or SI milliliters
  - [Mg](#magnagrain): magnagrain or magnadrop, 10³ grains or drops, 1 egg, 64 SI grams or 64 SI milliliters
  - [Hg](#hehagrain): hehagrain or hehadrop, 10⁶ grains or drops, 1 keg, 64 SI kilograms or 64 SI liters
- [Ge](#gravegg): gravegg, a unit of force, e×🜃, the weight of an egg, 18.3 e×z×p², about 0.63 SI newtons; a person whose mass is 1000 eggs weighs 1 MGe; Ge begins the German Gewalt, force or power
  - newton: newton, a unit of force, 1.6 Ge, the weight of 100 grams, about 1.004 SI newtons; pushing with a force of 1 newton over a distance of 1 SI meter takes 1 joule; a liter of water weighs 10 newtons and a pound weighs 5 newtons; it has no symbol, because N is the nona prefix
- [Gab](#gravabeat): grav a beat, a unit of jerk, 1 🜃 per beat, 18.3 z×p³; smooth elevators keep their jerk below about 0.2 Gab; “a beat” means per beat, as in “60 miles an hour”; “I have to admit… that jerk sure has the gift of gab”
- [Gez](#graveggzem): grav egg zem, also written 🜃ez, a unit of energy and torque, Ge×z, e×🜃×z, the energy needed to lift an egg 1 zem, 18.3 e×z²×p², about 0.25 SI joules; 4 Gez is a joule and 16 Gez a calorie; in terms of torque, a foot-pound is 6 Gez; Gez sounds like “gas”, and stepping on the gas pedal spends energy to accelerate; G is the typable form of 🜃, and the capital G keeps prefixed forms such as HGez from reading as Hg (keg)
- [🜃](#gravitas): grav, also written G, its typable form, as f is for ꊰ and l for ℓ, short for gravitās, Latin for heaviness, an Earth-based unit of acceleration, 18.3 mv per beat or 18.3 zem per beat squared, standard gravity rounded to within 0.01% (9.80665 SI meters per SI second squared); gravitās (grav) is like “gravity”, and like vel and tar, it is a Latin clipping; 🜃 is the alchemical symbol for earth (U+1F703); the force of gravity on an egg is 1 gravegg (Ge), about 0.63 SI newtons; lifting an egg 1 zem takes 1 Gez (Ge×z), about 0.25 SI joules; 1 grav per beat is 1 Gab
- [S](#season): season, a group of one hundred days, 10 xún; S for season; the [cornucopia](https://en.wikipedia.org/wiki/Cornucopia), the horn of plenty overflowing with the fruits and vegetables of the autumn harvest, links the hundred days of a season with the harvest; S and s are unrelated, like B and b: S is the season and s the second, even though a season is 9 million seconds, just as B is the bimester and b the beat, even though a bimester is 5.9 or 6 million beats; formerly called cot (C, short for cotta), a name that now belongs to 10² turns in general (Ȼ, cott); before that written H and, earlier still, ﾲ, the halfwidth Hangul letter pieup (U+FFB2), which looks like a capital H with a line at the bottom and was inspired by Baek-il (백일), the Korean celebration of the first 100 days of a baby’s life, whose first letter is pieup (ㅂ), and 百日宴 (bǎi rì yàn), the Chinese banquet for the same occasion; bǎi (百) is the Pinyin form of the Chinese character for one hundred
  - [piS](#positiveintegerseason): positive integer season, ⌊pi🝰 / 100⌋, 0 to 3
  - [niS](#negativeintegerseason): negative integer season, ⌊ni🝰 / 100⌋, -4 to -1
- [𓂣](#cubit): cubit, 10/9 zem; the Egyptian hieroglyph of a forearm with the palm down (U+130A3), the length from elbow to fingertip that a cubit measures, and cubit comes from Latin cubitum, elbow; formerly the ell (ℓ), a symbol that now tells the lili (l) apart from 1 and I
  - [knot](#decknot): knot, a unit of speed, 1 cubit per beat, 1 nautical mile per hour, 10/9 miles per hour, within 0.01% of the original knot
  - [nautical mile](#decnauticalmile): nautical mile, 4000 cubits, 10/9 miles, 1/22500 orth, about 1778 SI meters, the distance traveled in an hour at 1 knot; 4% shorter than the original nautical mile, because an hour is 4% shorter than a semuncia
- [🝮](#dechour): hour, the alchemical symbol for hour (U+1F76E), a twenty-fifth of a day, 40 milidays, 60 minutes, 3600 seconds, 0.96 semuncia, 57.6 bem; written as one b25 digit; as a general turn, 🝮̵, a twenty-fifth of a turn, 4 cent, 40 mil
  - [𐆒](#semunciahour): semuncia, Latin for half an uncia, the Roman fraction 1/24 (U+10192), the conventional hour, a twenty-fourth of a day, 41.♄ milidays, 25/24 hours, 60 bem, 3600 SI seconds; as a turn, a twenty-fourth of a turn, 15 degrees
- [hex](#hexadecimal): hexadecimal, base 16
- [HSL](#huesaturationlightness): hue saturation lightness
- [HSV](#huesaturationvalue): hue saturation value
- [i](#inch): inch, a sixteenth of a zem, 25 millimeters
- [ISO](#internationalorganizationforstandardization): [International Organization for Standardization](https://en.wikipedia.org/wiki/International_Organization_for_Standardization), the body behind ISO 8601 dates such as 1970-01-01 (ISO month date) and 1970-W01-4 (ISO week date)
- [J](#gravjoule): joule, 4 Gez, the energy needed to lift a cup (4 eggs) of water 1 zem, about 1.004 SI joules, a quarter of a calorie
- [j](#jing): jīng (经), a full circle around the Earth moving North or South through both Poles, a measure of latitude; short for 经圈 (jīngquān), “meridian circle,” to emphasize a full circle rather than a meridian, which can be a half circle; an uppercase “J” without a serif is a vertical line drawn from top to bottom, like a jīng running from the North Pole to the South Pole, with a curve at the bottom where the jīng turns to come back up the other side of the Earth; although not the same as the jīng in Běijīng (北京) and Nánjīng (南京), jīng (经) is related to North (Běi) and South (Nán); on a loom, 经 is the warp, the threads that run lengthwise
  - [dj](#decijing): decijīng, 10⁻¹ jīng (经)
  - [mj](#milijing): milijīng, a thousandth of a jīng (经)
- [kelvin](#deckelvin): kelvin, a unit of temperature that starts at absolute zero, the same size as a degree Celsius; 0 °C is 273.15 kelvins
- [a](#alpi): alpi, the 10⁻⁴ prefix, coined from अल्पक (alpaka), Sanskrit for minute, and alpaki, Polish for “of an alpaca”; a for alpi and arba (אַרְבַּע), Hebrew for four, for its four zeros; 10⁻⁴ day is an alpiday (a🝰), 10 beats; as a general turn, ⱥ (alp, short for alpiturn), 10⁻⁴ turn, a tenth of a mil; an alpizem, 10⁻⁴ zem, is about the width of a coarse alpaca hair; A, the 10⁴ prefix, is ayuta (अयुत), the Sanskrit myriad
- [l](#lili): lili, the 10⁻⁵ prefix, as in liliday (l🝰), the beat (b), and liliwěi (lw); also written ℓ to tell it apart from 1 and I; from Lilliputian, the Scandinavian lille and lilla (little), and 粒 (lì), Chinese for a grain or small particle; as a general turn, ł (lil, short for liliturn), 10⁻⁵ turn (as an angle, 0.0036 degrees, 13.5 arcseconds), a tenth of an alp; L, the 10⁵ prefix, is lakha, after the lakh (Sanskrit लक्ष, lakṣa), a hundred thousand
- [ly](#lightyear): light year, the distance light travels in 365.25 days, 23651826181452 Mz, about 0.23652 No
- [′](#decminute): minute, a fifteen-hundredth of a day, a sixtieth of an hour, 60 seconds, 0.♄ milidays, 0.96 bem, 57.6 SI seconds; written as one b6 digit followed by one b10 digit; the prime (′) can be a minute of time or of a coordinate; as a general turn, ′̵, a prime with a stroke, a fifteen-hundredth of a turn, 60 sec
  - [bem](#birunianequinoctialminute): Birunian equinoctial minute, a sixtieth of a semuncia, a fourteen-hundred-fortieth of a day, 0.♄η milidays, 25/24 minutes, 60 SI seconds
- [⬠](#pentaday): pentaday, a group of five days, half a xún, a pent of days; symbolized by a pentagon (⬠), which has five sides; its letter in acronyms is P, which is Ᵽ, five turns in general, without its stroke
  - [PoX](#pentadayofxun): pentaday of xún, 0 for 🝰oX 0 to 4 and 1 for 🝰oX 5 to 9
  - [PoB](#pentadayofbimester): pentaday of bimester, ⌊🝰oB / 5⌋, 0 to 11
  - [Pir](#pentadayinterquintilerange): pentaday interquintile range, 🝰oP 1 to 3, the three days between two lim
- [pascal](#decpascal): pascal, a unit of pressure, 1 milijoule per liter, 0.25 Ge/z², about 0.98 SI pascals; a magnapascal is 1 joule per liter, the pressure of a quarter zem or 4 inches of water; the pressure of 1 SI centimeter of water is 100 pascals; 1 zem of water is 4 magnapascals or 16 inches of water, as 1 zem is 4 SI decimeters or 16 inches; it has no symbol, because P is the pent
  - [bar](#decbar): bar, also called an atmosphere, a unit of pressure, 100 magnapascals, 10⁵ pascals, the pressure of 25 zem or 400 inches of water, about 0.98 SI bars, about 12.2 psi; within 0.01% of a technical atmosphere, the pressure of 10 SI meters of water; a standard atmosphere, which is close to the mean air pressure at sea level, is about 1.033 bars, 103.3 magnapascals, or 25.83 zem of water; not to be confused with a [barspoon](#barspoon)
  - [psi](#poundpersquareinch): pound per square inch, a unit of pressure, 2048 Ge/z², 8192 (2¹³) pascals, 2.048 zem of water, about 1.165 US customary pounds per square inch
  - [mmHg](#simillimeterofmercury): SI millimeter of mercury, a unit of pressure used for blood pressure, about 136 pascals; practically the same as a torr, 1/760 of a standard atmosphere
  - [lim](#liminalinterconnectingmargin): liminal interconnecting margin, the pair of days between two Pir, 🝰oP 4 and the following 🝰oP 0
- [mip](#multiplicativeinversepair): multiplicative inverse pair, two units whose product is 1, such as b and p, 🝰 and q, or m🝰 and Mq, or v and ʌ
- [mole](#decmole): mole, an amount of a substance, as many particles as there are daltons in a gram, 1.024 SI moles, about 6.167 × 10²³ particles; a mole of water has a mass of about 18.02 grams; redefined along with the gram and liter so that grams per mole, moles per liter, and pH keep their values; it has no symbol
- 🝱: month, a Gregorian calendar month, 28 to 31 days; the alchemical symbol for month (U+1F771), because a month is not a fixed number of days
- [NOAA](#nationaloceanicandatmosphericadministration): [National Oceanic and Atmospheric Administration](https://www.noaa.gov), source of the General Solar Position Calculations document
- [ॐ](#orthodromemeter): om, orthodrome meter, Dz, 10 zem, 4 SI meters, a ten-millionth of an orth; the Devanagari om (U+0950); a ten-millionth of a turn is ꝁ (kauk)
- [p](#perbeat): perbeat, once per beat, 1/b, the inverse of a beat; p is b flipped top to bottom, as the quotidie (q) is an upside-down d; products of e, z, and p give force (e×z×p²), energy (e×z²×p²), and power (e×z²×p³), and 1 🜃 is 18.3 z×p²
- [parhau](#parallaxhauhet): parallax hauhet, the distance at which 1 astronomical unit spans a hauh (ħ, 10⁻⁶ turn), 3.74 No / 𝜏, about 595.239 Ho or 2.51667 light years; parhau is also Welsh for “to continue” or “to endure”
- [q](#quotidie): quotidie (Latin for daily), once per day, the inverse of a day, 10⁻⁵ p; the letter q is an upside-down d, as the quotidie is the inverse of a day
  - [Mq](#magnaquotidie): magnaquotidie, 1000 quotidie, once per miliday, a hundredth of a p
  - [Lq](#lakhaquotidie): lakhaquotidie, 10⁵ quotidie, once per beat, another way to write the perbeat (p) also called the perbeat (p)
- Q: quadricentennial, 400 years, 146097 days, 20871 weeks, after which the Gregorian calendar repeats; uppercase like other groups of days, and unlike q, the quotidie
- [r](#rose): compass rose, a full **r**otation along the horizon, 360 compass degrees
  - [saa](#solarazimuthangle): solar azimuth angle, the direction of the Sun along the horizon measured clockwise from North
  - [mr](#milirose): compass milirose, a thousandth of a **r**otation along the horizon, 0.36 compass degrees
- [rad](#radian): radian, 1/𝜏 turns, 360/𝜏 degrees, 180/𝜋 degrees
- [RGB](#redgreenblue): red green blue
- [s](#second): second, a sixtieth of a minute, 1/90 milidays, 10/9 beats, 1 second = 0.96 SI seconds; as a general turn, sec, ꟍ, a ninety-thousandth of a turn
  - [Ds](#dekasecond): dekasecond, 10 seconds, 1/9 milidays, 9.6 SI seconds
  - [ds](#decisecond): decisecond, 10⁻¹ second, 1/900 milidays, 1/9 beats, 96 SI milliseconds
  - [sid](#secondintervaldifference): second interval difference, 1 SI second − 1 second, 1/24 second, 1/25 SI second, 40 SI milliseconds
  - [sis](#sisecond): SI second, a sixtieth of a bem, 25/24 seconds, 1/86.4 milidays, 1/86400 days
- [sphere](#decsphere): sphere, a unit of solid angle, every direction around a point, 2𝜏 or 4𝜋 steradians, about 12.57 steradians; the solid counterpart of the turn; a steradian is about 0.0796 spheres; it has no symbol
- [soi](#spinorbitinterval): spin orbit interval, a lunar day, 1.03505 days
  - [soy](#soiofyear): soi of year
  - [soB](#soiofbimester): soi of bimester
- [SI](#internationalsystemofunits): [International System of Units](https://en.wikipedia.org/wiki/International_System_of_Units#:~:text=the%20world%27s%20most%20widely%20used%20system%20of%20measurement)
- [sig](#sigram): SI gram, a thousandth of an SI kilogram, 15.625 grains, 0.9765625 grams, 15.625 cubic centizem of water, 1000 SI milligrams
  - [simg](#similligram): SI milligram, a thousandth of an SI gram, 1/64 grain
  - [sikg](#sikilogram): SI kilogram, the base unit of mass in the International System of Units, 15.625 Mg, 15625 cubic centizem of water, 1000 SI grams
- [sil](#siliter): SI liter, a cubic decimeter, 15625 drops, 0.9765625 liters
  - [siml](#similliliter): SI milliliter, a cubic centimeter, a thousandth of an SI liter, 15.625 drops
  - [siµl](#simicroliter): SI microliter, a cubic millimeter, a millionth of an SI liter, 0.015625 drops
- [sim](#simeter): SI meter, the base unit of length in the International System of Units, 2.5 zem, 10 decimeters
  - [sikm](#sikilometer): SI kilometer, 1000 SI meters, 2500 zem, 2.5 Mz
  - [sihm](#sihectometer): SI hectometer, 100 SI meters, 250 zem, a quarter Mz, a sixteenth of a mile
  - [sidm](#sidecimeter): SI decimeter, a tenth of an SI meter, 25 centizem, a quarter zem, 4 inches
  - [sicm](#sicentimeter): SI centimeter, a hundredth of an SI meter, 2.5 centizem, 0.4 inches
- [sikm/🝮](#sikilometersperhour): SI kilometers per hour, 1 sikm/🝮 = 0.625 mv; a mile per hour (m/🝮) is 1 mv or 1.6 sikm/🝮
- [sim²](#squaresimeter): square SI meter, 6.25 square zem
  - [sicm²](#squaresicentimeter): square SI centimeter, 6.25 square centizem
  - [sikm²](#squaresikilometer): square SI kilometer, 6.25 Mz²
  - [sicm³](#cubicsicentimeter): cubic SI centimeter, 1 SI milliliter, a thousandth of an SI liter, 15.625 drops
- [siN](#sinewton): SI newton, the force that accelerates 1 SI kilogram by 1 SI meter per SI second squared, about 1.593 Ge or 0.996 newtons
  - [siPa](#sipascal): SI pascal, a unit of pressure, 1 SI newton per square SI meter, a thousandth of an SI joule per SI liter, about 1.02 pascals
- [siJ](#sijoule): SI joule, 1 SI newton times 1 SI meter, about 3.98 Gez or 0.996 J
- [siW](#siwatt): SI watt, 1 SI joule per SI second, about 0.96 watts or 0.86 Jab
- [siC](#sicoulomb): SI coulomb, a unit of electric charge, the charge of about 6.24 × 10¹⁸ electrons, about 0.9986 coulombs
- [siV](#sivolt): SI volt, 1 SI joule per SI coulomb, about 0.997 volts
- [siA](#siampere): SI ampere, 1 SI coulomb per SI second, about 0.959 amperes
- [siΩ](#sielectricalohm): SI ohm, 1 SI volt per SI ampere, about 1.040 ohms
- [sol](#speedoflight): speed of light, 647551709.28 mv, 299792458 sim per sis
- [sos](#speedofsound): speed of sound at 15 degrees Celsius, 735.048 milivel, 326.688 meters per second, 340.3 meters per SI second
- [sda](#solardeclinationangle): solar declination angle, the latitude at which the Sun is directly overhead
- [sea](#solarelevationangle): solar elevation angle, the angle of the Sun above the horizon, negative when the Sun is below the horizon
- [𝜏](#tau): 2𝜋 or approximately 6.2831853
  - [𝜋](#taudividedby2): pi, 𝜏/2 or approximately 3.1415927
  - [ϡ](#taudividedby900): sampi, the Greek numeral for 900, 𝜏/900 or approximately 0.0069813 radians, 0.4 degrees
- [to🝰](#timeofday): time of day; typed tod; the time of deciday is tod🝰
  - [bod](#beginningofday): beginning of day, midnight at the start of the day, To🝰 0
  - [eod](#endofday): end of day, midnight at the end of the day, 1 day or 10⁵ beats after the bod
  - [pit](#positiveintervaltod): positive interval to🝰, the time since the start of the current day (previous midnight), equal to the to🝰
  - [nit](#negativeintervaltod): negative interval to🝰, pit − 1, the negative of the time until the start of the next day (next midnight)
  - [hms](#hourminutesecond): hour minute second, a to🝰 written as an hod, moh, and sisom triplet
  - [dsisa](#dailysisecondaggregate): daily SI second aggregate, SI seconds since midnight, to🝰 × 86400
  - [hsisa](#hourlysisecondaggregate): hourly SI second aggregate, SI seconds since the top of the hour, dsisa −⌊ 3600
  - [hod](#hourofday): hour of day in semuncia, ⌊dsisa / 3600⌋, 0 to 23
  - [moh](#minuteofhour): minute of hour in bem, ⌊hsisa / 60⌋, 0 to 59
  - [sisom](#sisecondofminute): SI second of minute, ⌊hsisa −⌊ 60⌋, 0 to 59
  - [mod](#milidayofday): miliday of day, ⌊to🝰 × 1000⌋, 0 to 999
  - [tom](#timeofmiliday): time of miliday, the part of a to🝰 left after its mod, to🝰 × 1000 −⌊ 1 milidays, 0 to under 100 beats
  - [til](#timeintegerlength): time integer length, the digit count of a to🝰 or offset written without a decimal separator, including leading zeros; its unit is 10^(-til) days
  - [som](#secondofmiliday): second of miliday, 0 to 89
  - [mst](#meansolartime): mean solar time, solar time based only on longitude and the Zone 0 to🝰
  - [ast](#apparentsolartime): apparent solar time, mst + eot(toy), solar time based on the actual position of the Sun
  - [law](#lightarcwhole): light arc whole, the time from sunrise to sunset, 1 − 🝯aw, sunset − sunrise
  - [lah](#lightarchalf): light arc half, law/2, the time from sunrise to solar noon or from solar noon to sunset
  - [🝯aw](#nightarcwhole): night arc whole, the time from sunset to sunrise, 1 − law
  - [🝯ah](#nightarchalf): night arc half, 🝯aw/2, the time from sunset to solar midnight or from solar midnight to sunrise
- ﾵ: tricennium, a 30-year lunar cycle, 10631 days; the halfwidth Hangul letter sios (ㅅ, U+FFB5), which starts 삽 (sap) and 삼십 (samsip), Korean readings of 卅 (thirty), and looks like Λ, the Greek numeral 30
- [t](#turn): turn, 360 degrees, 𝜏 or 2𝜋 radians
  - [ꊰ](#inverseturn): inverse turn, 1/t, also written f
  - Ɍ: rot, ronnaturn, 10²⁷ turns
  - Ɏ: yot, 10²⁴ turns
  - Ɇ: exa, exaturn, 10¹⁸ turns
  - [Ŧ](#ter): ter, 10¹² turns, a trillion turns
  - [Ꞥ](#nonaturn): non, short for nona, 10⁹ turns; N for nona, Latin for ninth, for its nine zeros
    - nobi: nona binary, 1024 hebi, 2³⁰ or 1073741824 turns; no symbol yet
  - [Ƶ](#zenaturn): zen, short for zena, 10⁸ turns, an ayuta of ayuta; Z for zena, after zenzizenzizenzic, the word Robert Recorde coined in 1557 for the eighth power, and for the zem, 10⁻⁸ orth
  - [Ꝁ](#kekaturn): kek, short for keka, 10⁷ turns; K for Kek, the Egyptian god of primordial darkness, and for koṭi (कोटि), the Sanskrit crore
  - [Ħ](#hehaturn): heh, short for heha, 10⁶ turns; H for Heh (Ḥeḥ, also Huh), the Egyptian god whose kneeling figure was the hieroglyph for a million, and for hexa (six zeros); h is also for half a dozen, 6, and for hanza, the word that the Witcher books by Andrzej Sapkowski most often use for a group of six: Geralt, Dandelion, Milva, Cahir, Regis, and Angoulême
    - hebi: heha binary, 1024 mabi, 2²⁰ or 1048576 turns; no symbol yet
  - [Ł](#lakhaturn): lakh, short for lakha, 10⁵ turns, named after the lakh, a hundred thousand in Indian English, the inverse of ł; L for the lakh (Sanskrit लक्ष, lakṣa), a hundred thousand
  - [Ⱥ](#ayutaturn): ayut, short for ayuta, 10⁴ turns, the inverse of ⱥ; A for ayuta (अयुत), the Sanskrit myriad, and for arba (אַרְבַּע), Hebrew for four, for its four zeros
  - [M̸](#magnaturn): magn, short for magna, the first four letters of magnus (great) and of magnitude, 10³ turns; M for magna, Latin for great, and the Roman numeral M (mille); an M̸ of days is M
    - [㎆̵](#mabiturn): mabi, magna binary, 2¹⁰ or 1024 turns, the binary counterpart of M̸; the square megabyte symbol ㎆ (U+3386) with a stroke
  - [Ȼ](#cottaturn): cott, short for cotta, 10² turns; cott is the first four letters of Cottus; after Cottus, one of the three hundred-handed giants of Greek and Roman mythology, the Hecatoncheires, whom the Romans called Centimanes (Latin centimani, hundred-handed), so that cotta and its partner centi both recall the hundred hands of the Centimanes, just as heha and hauhi recall Heh and Hauhet; C is also the Roman numeral C (centum); 100 days make a season, [S](#S)
  - [Đ](#dekaturn): dek, short for dekaturn, 10 turns; D with a stroke (U+0110), D for deka, spelled with a k like δέκα (déka), Greek for ten; a Đ of days is a dek, a dekaday, [D🝰](#Dd)
  - [Ᵽ](#pent): pent, short for penta, a pentaturn, five turns, P with a stroke (U+2C63), P for penta, Greek for five; a pent of days is a pentaday, [⬠](#P)
  - [đ](#deciturn): dec, short for deciturn, 10⁻¹ turn, 36 degrees, 𝜏/10 or 𝜋/5 radians; d with a stroke (U+0111), d for deci
  - [ȼ](#centiturn): cent, centiturn, a hundredth of a turn, 3.6 degrees, 𝜏/100 or 𝜋/50 radians
  - [₥](#militurn): mil, militurn, a thousandth of a turn, 0.36 degrees, 𝜏/1000 or 𝜋/500 radians
  - [ħ](#hauhiturn): hauh, short for hauhi, 10⁻⁶ turn; hauh is the first four letters of Hauhet, as kauk is of Kauket; h for Hauhet, the consort of Heh and an Egyptian goddess of infinity; h is also for half a dozen, 6, and for hanza, the word that the Witcher books by Andrzej Sapkowski most often use for a group of six: Geralt, Dandelion, Milva, Cahir, Regis, and Angoulême
  - ꝁ: kauk, short for kauki, 10⁻⁷ turn; kauk is the first four letters of Kauket; k for Kauket, the consort of Kek and an Egyptian goddess of darkness, and for koṭi (कोटि), the Sanskrit crore
  - [ꞥ](#naniturn): nan, short for nani, 10⁻⁹ turn; n for nani, from nano, Greek for dwarf, and nine
- [tzo](#timezoneoffset): time zone offset
- [u](#ounce): ounce (uncia in Latin), half an egg, 2 tablespoons, a sixteenth of a pound or pint, 500 grains or drops, 32 SI grams or SI milliliters
- [uto](#universaltimeoffset): universal time offset, the offset in d🝰 that turns a Zone 0 to🝰 into Universal Time; a tzo is an integer uto
  - [sto](#solartimeoffset): solar time offset, any offset added to a Zone 0 to🝰, can be combined with a to🝰 to make a to🝰−sto Dec time; represents a single longitude, whereas a tzo is one of the ten single-digit offsets of the Dec time zones
- [UTC](#coordinateduniversaltime): [Coordinated Universal Time](https://en.wikipedia.org/wiki/Coordinated_Universal_Time#:~:text=the%20primary%20time%20standard%20globally%20used%20to%20regulate%20clocks%20and%20time)
- [US](#unitedstates): [United States](https://en.wikipedia.org/wiki/Imperial_and_US_customary_measurement_systems)
- [UT](#universaltime): [Universal Time](https://en.wikipedia.org/wiki/Universal_Time#:~:text=a%20time%20standard%20based%20on%20Earth%27s%20rotation), a time standard based on the rotation of the Earth
- [v](#velocitas): vel, short for vēlōcitās, Latin for speed, ωr; vēlōcitās (vel) is like “velocity”, and vélo is French for bicycle, and riding a bicycle is likely to be faster than walking; 1 orth per day, 1000 miles per hour (m/🝮), roughly 1.36 times the speed of sound
  - [Mv](#magnavel): magnavel, 10³ vel, *M*ωr, 1000 orth per day, 1 Mo per day, approximately 0.1544% of the speed of light
  - [mv](#milivel): milivel, mωr, 1 mile per hour (m/🝮), 1.6 kilometers per hour, 0.♂ meters per second, 1 zem per beat, approximately 0.136% of the speed of sound
- [ʌ](#tarditas): tar, short for tarditās, Latin for slowness, the inverse of a vel, 1/v, 🝰/o, b/Mz, a unit of slowness; tarditās (tar) is like “tardy”, and moving across a tar pit is slow; vel and tar are three-letter Latin clippings that pair fast with slow; symbolized by an upside-down v (ʌ), because a tar turns a vel upside down; using the International Phonetic Alphabet, the English pronunciation of “[up](https://en.wiktionary.org/wiki/up#Pronunciation:~:29%3A%20/-,%CA%8Cp,-/%2C%20%5B%CA%8Cp%CC%9A%5D&text=%29%3A%20/-,%CA%8Cp,-/%2C%20%5B%CA%8C%CA%94p)” can be written as ʌp
- [volt](#decvolt): volt, a unit of voltage, 1 joule per coulomb, 1 watt per ampere, 1 Jab per Cab, about 1.003 SI volts; it has no symbol, because V and v differ only in case and v is the vel
  - [ampere](#decampere): ampere, a unit of electric current, 1 coulomb per second, 0.9 Cab, about 1.043 SI amperes; an ampere-hour is 3600 coulombs, about 0.14% larger than an SI ampere-hour; it has no symbol, because A is the ayuta prefix
  - [coulomb](#deccoulomb): coulomb, a unit of electric charge, the charge of exactly 6.25 × 10¹⁸ electrons, about 1.0014 SI coulombs; 16 coulombs are the charge of 10²⁰ electrons; it has no symbol, because C is the cotta prefix
  - [Cab](#coulombabeat): coulomb a beat, the default unit of electric current, 1 coulomb per beat, 10/9 amperes, 6.25 × 10¹⁸ electrons per beat, about 1.16 SI amperes; a volt times a Cab is a Jab, as a volt times an ampere is a watt; a cab carries passengers and charges them
  - [ohm](#decohm): ohm, a unit of electrical resistance, 1 volt per ampere, 1 watt per ampere squared, about 0.961 SI ohms; not to be confused with the om ([ॐ](#om)), a unit of length
  - farad: farad, a unit of electrical capacitance, the ability to store charge, 1 coulomb per volt, about 0.999 SI farads; a capacitor of 1 farad charged to 1 volt holds 1 coulomb; a farad times an ohm is a second; it has no symbol, because f is the inverse turn
  - henry: henry, a unit of electrical inductance, the opposition of a coil to a change in current, 1 volt second per ampere, about 0.923 SI henries; a voltage of 1 volt across a coil of 1 henry changes its current by 1 ampere every second; a henry divided by an ohm is a second; it has no symbol, because H is the heha prefix
- [watt](#gravwatt): watt, 1 J per second, 3.6 Gez per beat, 0.9 Jab, about 1.05 SI watts; an old 100 SI watt light bulb uses about 96 watts
- [Jab](#jouleabeat): joule a beat, the default unit of power, 1 J per beat, 4 Gez per beat, 10/9 watts, 73.2 e×z²×p³, about 1.16 SI watts; a person who eats 2000 Calories a day averages 80 Jab; “a beat” means per beat, as in “60 miles an hour”; a jab is a quick burst of power
  - horsepower: horsepower, a unit of power, 640 Jab, 160 calories per beat, 2560 Gez per beat, about 711 watts or 744 SI watts, 0.3% less than a US customary horsepower; the power needed to lift 160 liters of water 1 zem every beat
- W: week, 7 days; uppercase like other groups of days
- [w](#wei): wěi (纬), parallel, a full circle around the Earth moving East or West at the same latitude, a measure of longitude; short for 纬圈 (wěiquān), “latitude circle”; can be thought of as a measure of the **w**idth of a jīng on **E**arth; “w” is written from left to right, like a wěi running from **W**est to **E**ast across a map, starts the word “width,” as in the width of a map, and is one of the widest letters in proportional fonts; on a loom, 纬 is the weft, the threads that run crosswise
  - [dw](#deciwei): deciwěi, 10⁻¹ wěi (纬), a tenth of a parallel
  - [mw](#miliwei): miliwěi, a thousandth of a wěi (纬), a thousandth of a parallel
  - [hw](#hauhiwei): hauhiwěi, 10⁻⁶ wěi (纬), a millionth of a parallel
- [ꭓ](#octave): octave, a twofold change in frequency; going up one octave multiplies the frequency by 2, going down one octave multiplies the frequency by 0.5, and ꭓ (Latin chi, U+AB53) looks like the multiplication sign and like chi (χ), the first letter in chroma
  - [dꭓ](#decioctave): decioctave, 10⁻¹ octave
- [X](#xun): xún (旬), the Chinese ten-day week, a group of ten days, 2 pentadays; also the Roman numeral X
  - [piX](#positiveintegerxun): positive integer xún, ⌊pi🝰 / 10⌋, 0 to 36
  - [niX](#negativeintegerxun): negative integer xún, ⌊ni🝰 / 10⌋, -37 to -1
  - [miX](#mixedintegerxun): mixed integer xún, the first two digits of an niS mi🝰: a negative niS digit under a vinculum followed by the xún elapsed in that season, which together equal an niX, e.g. 2̄3 = -20 + 3 = -17
  - [Xir](#xuninterdecilerange): xún interdecile range, 🝰oX 1 to 8, the days between 🝰oX 0 and 9
- [y](#year): year
  - Ay: an ayuta of years, 10⁴ years; the digits of a year number count 10⁴ years (Ay), millennia (My), centuries (Cy), decades (Dy), and years (y): AMCDy
  - [my](#miliyear): miliyear, a thousandth of a year
  - [yoe](#yearofera): year of era, integer years since the Dec epoch
  - [eya](#epochalyearaggregate): epochal year aggregate, yoe + toy, years since the Dec epoch including the fraction of the current year
  - [toy](#timeofyear): time of year, the fraction of the year that has elapsed, eya −⌊ 1, ada / syl
  - [y🝱d](#yearmonthday): year month day, a Gregorian calendar date triplet
  - [syl](#solaryearlength): solar year length, 365 or 366 days, pi🝰 − ni🝰
  - [lyl](#lunaryearlength): lunar year length, 354 or 355 days
  - [cey](#commonerayear): common era year, an ISO 8601 (Gregorian calendar) year number
  - [Qoe](#quadricentennialofera): quadricentennial of era, quadricentennials since the Dec epoch
  - [yoQ](#yearofquadricentennial): year of quadricentennial, years since the start of the current quadricentennial, 0 to 399
  - [yoﾵ](#yearoftricennium): year of tricennium, lunar years since the start of the current 30-year lunar cycle, 0 to 29
  - [🝱oy](#monthofyear): month of year, zero-based, 🝱oy 0 is March
  - [Woy](#weekofyear): week of year, (boydoW + boW) / 7, 0 to 53, where boydoW (beginning of year day of week) is the 🝰oW of Day 0
  - [Wo🝱](#weekofmonth): week of month
- [z](#zoneequatorialmeter): zem, zone equatorial meter, 4 decimeters, 16 inches, 10⁻⁸ orth, so z is also the 10⁻⁸ prefix, zemi (zo = z), and Z, the 10⁸ prefix, is zena; as a general turn, ƶ (zem), 10⁻⁸ turn
  - [Mz²](#squaremagnazem): square magnazem, a million square zem, 16 hectares, 1600 ares, 40 acres, 0.16 square kilometers, 0.0625 square miles
  - [Cz](#cottazem): cottazem, 100 zem, 1 ho, 40 meters
  - [Mz](#magnazem): magnazem, 1000 zem, 400 meters, a quarter mile
  - [z²](#squarezem): square zem, 16 square decimeters, 1.♅ square feet, 256 square inches
  - [cz²](#squarecentizem): square centizem, a ten-thousandth of a square zem, 16 square millimeters
  - [Dz²](#squaredekazem): square dekazem, 16 square meters, 19.75 square yards, 100 square zem
  - [z³](#cubiczem): cubic zem, 1 keg (mnemonic device: kiloegg), 1000 eggs, the weight or volume of a cubic zem of water, 64 SI kilograms or SI liters, 62.5 liters, a million grains or drops, half a barrel
    - ton: ton, also called a tonne or metric ton, 16 kegs, 4 hogsheads, 1000 quarts or liters, 2000 pounds or pints, a million grams, 16 Hg, 1024 SI kilograms or SI liters
  - [dz³](#cubicdecizem): cubic decizem, 1000 drops, 64 SI milliliters, 2 ounces, 1 egg
  - [cz³](#cubiccentizem): cubic centizem, 1 drop, 64 SI microliters
  - [dz](#decizem): decizem, 10⁻¹ zem, 4 centimeters
  - [cz](#centizem): centizem, a hundredth of a zem, 4 millimeters
  - [mz](#milizem): milizem, a thousandth of a zem, 0.4 millimeters

Back to top

## References

Hinnant, Howard. 2021+185. *`chrono`-Compatible Low-Level Date Algorithms*. <https://howardhinnant.github.io/date_algorithms>.

Krabben, Thijs, Birgit I. Molier, Annemieke Houwink, Johan S. Rietman, Jaap H. Buurke, and Gerdienke B. Prange. 2011+023. “Circle Drawing as Evaluative Movement Task in Stroke Rehabilitation: An Explorative Study.” *Journal of NeuroEngineering and Rehabilitation* 8 (2011+023): 15. <https://doi.org/10.1186/1743-0003-8-15>.

## Footnotes

## Reuse

[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[^1]: [Newton, Isaac](https://en.wikipedia.org/wiki/Isaac_Newton#:~:text=an%20English%20polymath). 1704. *Opticks*. <https://doi.org/10.5479/sil.302475.39088000644674>.

[^2]: [Goss, Clint](https://www.clintgoss.com). 2022+098. *The Color of Sound*. <https://www.flutopedia.com/sound_color.htm>.

[^3]: [Collignon, Claude Boniface](https://en.wikipedia.org/wiki/Claude_Boniface_Collignon#:~:text=a%20French%20attorney%20who%20contributed%20to%20scientific%20and%20social%20reforms%20in%20the%20time%20of%20the%20French%20Revolution). 1788. *Découverte d’étalons justes, naturels, invariables et universels*. <https://archive.org/details/dcouvertedtalon00collgoog/page/n68/mode/2up>.

[^4]: [Agnoli, Paolo](http://www.paoloagnoli.it) & [D’Agostini, Giulio](https://www.roma1.infn.it/~dagos). 2004+330. *Why does the meter beat the second?* <https://arxiv.org/abs/physics/0412078>.

[^5]: [Hinnant, Howard](https://howardhinnant.github.io). 2021+185. *`chrono`-Compatible Low-Level Date Algorithms*. <https://howardhinnant.github.io/date_algorithms.html>.
