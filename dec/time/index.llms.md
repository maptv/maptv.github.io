# Declock

Code

Introducing Declock, a timekeeping system that displays time in decimal days and redefines hours, minutes, and seconds.

Author

[Martin Laptev](https://maptv.github.io)

Published

2026+285

Modified

2026+300

![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iODI5LjY4NzUiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyIgeGxpbms9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGxpbmsiIGNsYXNzPSJmbG93Y2hhcnQgZGVjbmF2LXN2ZyIgdmlld2JveD0iMCAwIDgyOS42ODc1IDk0IiByb2xlPSJncmFwaGljcy1kb2N1bWVudCBkb2N1bWVudCIgYXJpYS1yb2xlZGVzY3JpcHRpb249ImZsb3djaGFydC12MiIgaGVpZ2h0PSI5NCI+CjxnPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRFbmQiIGNsYXNzPSJtYXJrZXIgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTAgMTAiIHJlZng9IjUiIHJlZnk9IjUiIG1hcmtlcnVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgbWFya2Vyd2lkdGg9IjgiIG1hcmtlcmhlaWdodD0iOCIgb3JpZW50PSJhdXRvIj48cGF0aCBkPSJNIDAgMCBMIDEwIDUgTCAwIDEwIHoiIGNsYXNzPSJhcnJvd01hcmtlclBhdGgiIHN0eWxlPSJzdHJva2Utd2lkdGg6IDE7IHN0cm9rZS1kYXNoYXJyYXk6IDEsIDA7IiAvPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRTdGFydCIgY2xhc3M9Im1hcmtlciBmbG93Y2hhcnQtdjIiIHZpZXdib3g9IjAgMCAxMCAxMCIgcmVmeD0iNC41IiByZWZ5PSI1IiBtYXJrZXJ1bml0cz0idXNlclNwYWNlT25Vc2UiIG1hcmtlcndpZHRoPSI4IiBtYXJrZXJoZWlnaHQ9IjgiIG9yaWVudD0iYXV0byI+PHBhdGggZD0iTSAwIDUgTCAxMCAxMCBMIDEwIDAgeiIgY2xhc3M9ImFycm93TWFya2VyUGF0aCIgc3R5bGU9InN0cm9rZS13aWR0aDogMTsgc3Ryb2tlLWRhc2hhcnJheTogMSwgMDsiIC8+PC9tYXJrZXI+PG1hcmtlciBpZD0ibWVybWFpZC0xNzg5Nzk1ODg3NTk3X2Zsb3djaGFydC12Mi1jaXJjbGVFbmQiIGNsYXNzPSJtYXJrZXIgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTAgMTAiIHJlZng9IjExIiByZWZ5PSI1IiBtYXJrZXJ1bml0cz0idXNlclNwYWNlT25Vc2UiIG1hcmtlcndpZHRoPSIxMSIgbWFya2VyaGVpZ2h0PSIxMSIgb3JpZW50PSJhdXRvIj48Y2lyY2xlIGN4PSI1IiBjeT0iNSIgcj0iNSIgY2xhc3M9ImFycm93TWFya2VyUGF0aCIgc3R5bGU9InN0cm9rZS13aWR0aDogMTsgc3Ryb2tlLWRhc2hhcnJheTogMSwgMDsiPjwvY2lyY2xlPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItY2lyY2xlU3RhcnQiIGNsYXNzPSJtYXJrZXIgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTAgMTAiIHJlZng9Ii0xIiByZWZ5PSI1IiBtYXJrZXJ1bml0cz0idXNlclNwYWNlT25Vc2UiIG1hcmtlcndpZHRoPSIxMSIgbWFya2VyaGVpZ2h0PSIxMSIgb3JpZW50PSJhdXRvIj48Y2lyY2xlIGN4PSI1IiBjeT0iNSIgcj0iNSIgY2xhc3M9ImFycm93TWFya2VyUGF0aCIgc3R5bGU9InN0cm9rZS13aWR0aDogMTsgc3Ryb2tlLWRhc2hhcnJheTogMSwgMDsiPjwvY2lyY2xlPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItY3Jvc3NFbmQiIGNsYXNzPSJtYXJrZXIgY3Jvc3MgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTEgMTEiIHJlZng9IjEyIiByZWZ5PSI1LjIiIG1hcmtlcnVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgbWFya2Vyd2lkdGg9IjExIiBtYXJrZXJoZWlnaHQ9IjExIiBvcmllbnQ9ImF1dG8iPjxwYXRoIGQ9Ik0gMSwxIGwgOSw5IE0gMTAsMSBsIC05LDkiIGNsYXNzPSJhcnJvd01hcmtlclBhdGgiIHN0eWxlPSJzdHJva2Utd2lkdGg6IDI7IHN0cm9rZS1kYXNoYXJyYXk6IDEsIDA7IiAvPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItY3Jvc3NTdGFydCIgY2xhc3M9Im1hcmtlciBjcm9zcyBmbG93Y2hhcnQtdjIiIHZpZXdib3g9IjAgMCAxMSAxMSIgcmVmeD0iLTEiIHJlZnk9IjUuMiIgbWFya2VydW5pdHM9InVzZXJTcGFjZU9uVXNlIiBtYXJrZXJ3aWR0aD0iMTEiIG1hcmtlcmhlaWdodD0iMTEiIG9yaWVudD0iYXV0byI+PHBhdGggZD0iTSAxLDEgbCA5LDkgTSAxMCwxIGwgLTksOSIgY2xhc3M9ImFycm93TWFya2VyUGF0aCIgc3R5bGU9InN0cm9rZS13aWR0aDogMjsgc3Ryb2tlLWRhc2hhcnJheTogMSwgMDsiIC8+PC9tYXJrZXI+PGcgY2xhc3M9InJvb3QiPjxnIGNsYXNzPSJjbHVzdGVycyI+PC9nPjxnIGNsYXNzPSJlZGdlUGF0aHMiPjxwYXRoIGQ9Ik0xMjAuOTIyLDQ3TDEyNS4wODksNDdDMTI5LjI1NSw0NywxMzcuNTg5LDQ3LDE0NS4yNTUsNDdDMTUyLjkyMiw0NywxNTkuOTIyLDQ3LDE2My40MjIsNDdMMTY2LjkyMiw0NyIgaWQ9IkxfQV9CXzAiIGNsYXNzPSJlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGVkZ2UtdGhpY2tuZXNzLW5vcm1hbCBlZGdlLXBhdHRlcm4tc29saWQgZmxvd2NoYXJ0LWxpbmsiIHN0eWxlPSI7IiBkYXRhLWVkZ2U9InRydWUiIGRhdGEtZXQ9ImVkZ2UiIGRhdGEtaWQ9IkxfQV9CXzAiIGRhdGEtcG9pbnRzPSJXM3NpZUNJNk1USXdMamt5TVRnM05Td2llU0k2TkRkOUxIc2llQ0k2TVRRMUxqa3lNVGczTlN3aWVTSTZORGQ5TEhzaWVDSTZNVGN3TGpreU1UZzNOU3dpZVNJNk5EZDlYUT09IiBtYXJrZXItZW5kPSJ1cmwoI21lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRFbmQpIiAvPjxwYXRoIGQ9Ik0yOTUuNzAzLDQ3TDI5OS44Nyw0N0MzMDQuMDM2LDQ3LDMxMi4zNyw0NywzMjAuMDM2LDQ3QzMyNy43MDMsNDcsMzM0LjcwMyw0NywzMzguMjAzLDQ3TDM0MS43MDMsNDciIGlkPSJMX0JfQ18wIiBjbGFzcz0iZWRnZS10aGlja25lc3Mtbm9ybWFsIGVkZ2UtcGF0dGVybi1zb2xpZCBlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGZsb3djaGFydC1saW5rIiBzdHlsZT0iOyIgZGF0YS1lZGdlPSJ0cnVlIiBkYXRhLWV0PSJlZGdlIiBkYXRhLWlkPSJMX0JfQ18wIiBkYXRhLXBvaW50cz0iVzNzaWVDSTZNamsxTGpjd016RXlOU3dpZVNJNk5EZDlMSHNpZUNJNk16SXdMamN3TXpFeU5Td2llU0k2TkRkOUxIc2llQ0k2TXpRMUxqY3dNekV5TlN3aWVTSTZORGQ5WFE9PSIgbWFya2VyLWVuZD0idXJsKCNtZXJtYWlkLTE3ODk3OTU4ODc1OTdfZmxvd2NoYXJ0LXYyLXBvaW50RW5kKSIgLz48cGF0aCBkPSJNNDcxLjUzMSw0N0w0NzUuNjk4LDQ3QzQ3OS44NjUsNDcsNDg4LjE5OCw0Nyw0OTUuODY1LDQ3QzUwMy41MzEsNDcsNTEwLjUzMSw0Nyw1MTQuMDMxLDQ3TDUxNy41MzEsNDciIGlkPSJMX0NfRF8wIiBjbGFzcz0iZWRnZS10aGlja25lc3Mtbm9ybWFsIGVkZ2UtcGF0dGVybi1zb2xpZCBlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGZsb3djaGFydC1saW5rIiBzdHlsZT0iOyIgZGF0YS1lZGdlPSJ0cnVlIiBkYXRhLWV0PSJlZGdlIiBkYXRhLWlkPSJMX0NfRF8wIiBkYXRhLXBvaW50cz0iVzNzaWVDSTZORGN4TGpVek1USTFMQ0o1SWpvME4zMHNleUo0SWpvME9UWXVOVE14TWpVc0lua2lPalEzZlN4N0luZ2lPalV5TVM0MU16RXlOU3dpZVNJNk5EZDlYUT09IiBtYXJrZXItZW5kPSJ1cmwoI21lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRFbmQpIiAvPjxwYXRoIGQ9Ik02NDYuNjA5LDQ3TDY1MC43NzYsNDdDNjU0Ljk0Myw0Nyw2NjMuMjc2LDQ3LDY3MC45NDMsNDdDNjc4LjYwOSw0Nyw2ODUuNjA5LDQ3LDY4OS4xMDksNDdMNjkyLjYwOSw0NyIgaWQ9IkxfRF9FXzAiIGNsYXNzPSJlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGVkZ2UtdGhpY2tuZXNzLW5vcm1hbCBlZGdlLXBhdHRlcm4tc29saWQgZmxvd2NoYXJ0LWxpbmsiIHN0eWxlPSI7IiBkYXRhLWVkZ2U9InRydWUiIGRhdGEtZXQ9ImVkZ2UiIGRhdGEtaWQ9IkxfRF9FXzAiIGRhdGEtcG9pbnRzPSJXM3NpZUNJNk5qUTJMall3T1RNM05Td2llU0k2TkRkOUxIc2llQ0k2TmpjeExqWXdPVE0zTlN3aWVTSTZORGQ5TEhzaWVDSTZOamsyTGpZd09UTTNOU3dpZVNJNk5EZDlYUT09IiBtYXJrZXItZW5kPSJ1cmwoI21lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRFbmQpIiAvPjwvZz48ZyBjbGFzcz0iZWRnZUxhYmVscyI+PGcgY2xhc3M9ImVkZ2VMYWJlbCI+PGcgY2xhc3M9ImxhYmVsIiBkYXRhLWlkPSJMX0FfQl8wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgwLCAwKSI+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjAiIGhlaWdodD0iMCI+PGRpdiBjbGFzcz0ibGFiZWxCa2ciIGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHA+PHNwYW4gY2xhc3M9ImVkZ2VMYWJlbCI+PC9zcGFuPjwvcD4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjxnIGNsYXNzPSJlZGdlTGFiZWwiPjxnIGNsYXNzPSJsYWJlbCIgZGF0YS1pZD0iTF9CX0NfMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMCwgMCkiPjxmb3JlaWdub2JqZWN0IHdpZHRoPSIwIiBoZWlnaHQ9IjAiPjxkaXYgY2xhc3M9ImxhYmVsQmtnIiBkYXRhLXhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5L3hodG1sIiBzdHlsZT0iZGlzcGxheTogdGFibGUtY2VsbDsgd2hpdGUtc3BhY2U6IG5vd3JhcDsgbGluZS1oZWlnaHQ6IDEuNTsgbWF4LXdpZHRoOiAyMDBweDsgdGV4dC1hbGlnbjogY2VudGVyOyI+CjxwPjxzcGFuIGNsYXNzPSJlZGdlTGFiZWwiPjwvc3Bhbj48L3A+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48ZyBjbGFzcz0iZWRnZUxhYmVsIj48ZyBjbGFzcz0ibGFiZWwiIGRhdGEtaWQ9IkxfQ19EXzAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDAsIDApIj48Zm9yZWlnbm9iamVjdCB3aWR0aD0iMCIgaGVpZ2h0PSIwIj48ZGl2IGNsYXNzPSJsYWJlbEJrZyIgZGF0YS14bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IHRhYmxlLWNlbGw7IHdoaXRlLXNwYWNlOiBub3dyYXA7IGxpbmUtaGVpZ2h0OiAxLjU7IG1heC13aWR0aDogMjAwcHg7IHRleHQtYWxpZ246IGNlbnRlcjsiPgo8cD48c3BhbiBjbGFzcz0iZWRnZUxhYmVsIj48L3NwYW4+PC9wPgo8L2Rpdj4KPC9mb3JlaWdub2JqZWN0PjwvZz48L2c+PGcgY2xhc3M9ImVkZ2VMYWJlbCI+PGcgY2xhc3M9ImxhYmVsIiBkYXRhLWlkPSJMX0RfRV8wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgwLCAwKSI+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjAiIGhlaWdodD0iMCI+PGRpdiBjbGFzcz0ibGFiZWxCa2ciIGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHA+PHNwYW4gY2xhc3M9ImVkZ2VMYWJlbCI+PC9zcGFuPjwvcD4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvZz48ZyBjbGFzcz0ibm9kZXMiPjxhIGhyZWY9Ii4uLy4uL2RlYyIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUEtMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNjQuNDYwOTM3NSwgNDcpIj48cmVjdCBjbGFzcz0iYmFzaWMgbGFiZWwtY29udGFpbmVyIiBzdHlsZSB4PSItNTYuNDYwOTM3NSIgeT0iLTM5IiB3aWR0aD0iMTEyLjkyMTg3NSIgaGVpZ2h0PSI3OCIgLz48ZyBjbGFzcz0ibGFiZWwiIHN0eWxlIHRyYW5zZm9ybT0idHJhbnNsYXRlKC0yNi40NjA5Mzc1LCAtMjQpIj48cmVjdCAvPjxmb3JlaWdub2JqZWN0IHdpZHRoPSI1Mi45MjE4NzUiIGhlaWdodD0iNDgiPjxkaXYgZGF0YS14bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IHRhYmxlLWNlbGw7IHdoaXRlLXNwYWNlOiBub3dyYXA7IGxpbmUtaGVpZ2h0OiAxLjU7IG1heC13aWR0aDogMjAwcHg7IHRleHQtYWxpZ246IGNlbnRlcjsiPgo8c3BhbiBjbGFzcz0ibm9kZUxhYmVsIj4KPHA+CkRlYwo8L3A+CjxwPjwvcD48L3NwYW4+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48L2E+PGEgaHJlZj0iLi4vLi4vZGVjL2RhdGUiIGNsYXNzPSJkZWNuYXYtbGluayBuby1leHRlcm5hbCI+PGcgY2xhc3M9Im5vZGUgZGVmYXVsdCIgaWQ9ImZsb3djaGFydC1CLTEiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzMy4zMTI1LCA0NykiPjxyZWN0IGNsYXNzPSJiYXNpYyBsYWJlbC1jb250YWluZXIiIHN0eWxlIHg9Ii02Mi4zOTA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNC43ODEyNSIgaGVpZ2h0PSI3OCIgLz48ZyBjbGFzcz0ibGFiZWwiIHN0eWxlIHRyYW5zZm9ybT0idHJhbnNsYXRlKC0zMi4zOTA2MjUsIC0yNCkiPjxyZWN0IC8+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjY0Ljc4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgpkYXRlCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48YSBocmVmPSIuLi8uLi9kZWMvdGltZSIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUMtMiIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNDA4LjYxNzE4NzUsIDQ3KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTYyLjkxNDA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNS44MjgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuOTE0MDYyNSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNjUuODI4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgp0aW1lCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48YSBocmVmPSIuLi8uLi9kZWMvc25hcCIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUQtMyIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNTg0LjA3MDMxMjUsIDQ3KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTYyLjUzOTA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNS4wNzgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuNTM5MDYyNSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNjUuMDc4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgpzbmFwCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48YSBocmVmPSIuLi8uLi9kZWMvc3BhbiIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUUtNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNzU5LjE0ODQzNzUsIDQ3KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTYyLjUzOTA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNS4wNzgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuNTM5MDYyNSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNjUuMDc4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgpzcGFuCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48L2c+PC9nPjwvZz48L3N2Zz4=)

#### 0 Declock

My website provides many examples of the [Quarto](https://quarto.org) publishing and the [Dec](../../dec) ([Dec](#dec)) measurement systems in action. I leverage Quarto support for the [Observable](https://observablehq.com/) data analysis and visualization system to create animated and interactive graphics like the [bar📊charts](https://en.wikipedia.org/wiki/Bar_chart) clocks🕓, [solar☀️terminator](https://en.wikipedia.org/wiki/Terminator_%28solar%29#:~:text=a%20moving%20line%20that%20divides%20the%20daylit%20side%20and%20the%20dark%20night%20side%20of%20a%20planetary%20body) map🗺, [Earth🌍orbit](https://en.wikipedia.org/wiki/Earth%27s_orbit) diagram, and [daylight](https://en.wikipedia.org/wiki/Daylight#:~:text=the%20combination%20of%20all%20direct%20and%20indirect%20sunlight%20during%20the%20daytime) [area chart](https://en.wikipedia.org/wiki/Area_chart#:~:text=The%20area%20between%20axis%20and%20line%20are%20commonly%20emphasized%20with%20colors) below.

This article focuses on the Dec clock (Declock) [metric](https://en.wikipedia.org/wiki/Metric_time#:~:text=the%20measure%20of%20time%20intervals%20using%20the%20metric%20system) [decimal](https://en.wikipedia.org/wiki/Decimal_time#:~:text=the%20representation%20of%20the%20time%20of%20day%20using%20units%20which%20are%20decimally%20related) [time standard](https://en.wikipedia.org/wiki/Time_standard#:~:text=a%20specification%20for%20measuring%20time), but also builds on the Dec [calendar](https://en.wikipedia.org/wiki/Calendar#:~:text=a%20system%20of%20organizing%20days) (Decalendar) described in [the previous article](../../dec/date) in my series on the Dec measurement system. While Decalendar counts whole days and groups them into years and [multiples](https://en.wikipedia.org/wiki/Multiple_%28mathematics%29#:~:text=the%20product%20of%20any%20quantity%20and%20an%20integer) of days, Declock measures [fractional days](https://en.wikipedia.org/wiki/Decimal_time#Fractional_days:~:text=a%20decimal%20fraction%20of%20a%20day) and [submultiples](https://en.wikipedia.org/wiki/Multiple_%28mathematics%29#:~:text=of%20%22a%20being-,a%20unit%20fraction,-of%20b%22%20%28a) of days.

Unlike Decalendar, Declock often uses [metric prefixes](https://en.wikipedia.org/wiki/Metric_prefix#:~:text=a%20unit%20prefix%20that%20precedes%20a%20basic%20unit%20of%20measure%20to%20indicate%20a%20multiple%20or%20submultiple%20of%20the%20unit) like [centi](https://en.wikipedia.org/wiki/Centi-#:~:text=a%20unit%20prefix%20in%20the%20metric%20system%20denoting%20a%20factor%20of%20one%20hundredth) or [mili](https://en.wikipedia.org/wiki/Milli-#:~:text=a%20unit%20prefix%20in%20the%20metric%20system%20denoting%20a%20factor%20of%20one%20thousandth). The two bar chart clocks each show [decidays](https://en.wikipedia.org/wiki/Decimal_time#:~:text=dividing%20the%20day%20into%2010%20decidays) at the top, [milidays](https://en.wikipedia.org/wiki/Unit_of_time#:~:text=1.44%20minutes%2C%20or%2086.4%20seconds) in the middle, and [beats](https://en.wikipedia.org/wiki/Decimal_time#:~:text=which%20would%20be-,1/100%2C000%20day,-%2C%20or%20864%20milliseconds) at the bottom. Together, they display the time since the start, , and until the end, , of the day in Zone , the Dec [time zone](https://en.wikipedia.org/wiki/Time_zone#:~:text=an%20area%20which%20observes%20a%20uniform%20standard%20time) chosen by the red⭕️circle on the map.

To rotate the globe🌐in the Earth🌏orbit diagram, drag the red circle horizontally↔︎️or slide the red🔴dot on the daylight area chart vertically↕. The red circle’s vertical position determines the yearly daylight pattern visualized by the area chart. Shift the vertical red—line on the area chart horizontally to move the globe along the ellipse of the Earth🌎orbit.

#### Bar chart clocks

#### Longitude latitude map

#### Daylight area chart

#### 1 Annual day aggregate (ada)

The red line indicates a “day of year” ([🝰oy](#doy)): , which identifies a day in a year like a [Gregorian calendar](https://en.wikipedia.org/wiki/Gregorian_calendar#:~:text=the%20calendar%20used%20in%20most%20parts%20of%20the%20world) month and “day of month” ([🝰o🝱](#dom)). The red dot denotes a “time of day” ([to🝰](#tod)): , which specifies a point in a day like an “hour minute second” ([hms](#hms)) triplet. Together, a [🝰oy](#doy) and [to🝰](#tod) can form an “annual day aggregate” ([ada](#ada)):  + / 1000 = .

$$\begin{split}
\text{🝰oy} &= \lfloor\text{ada}\rfloor \\
&= \text{ada} - \text{to🝰}
\end{split}
\tag{1}$$

As their names suggest, [🝰oy](#doy) and [ada](#ada) are measured in days. The [measurement unit](https://en.wikipedia.org/wiki/Unit_of_measurement#:~:text=a%20definite%20magnitude%20of%20a%20quantity) of a [to🝰](#tod) can be a day or a [submultiple](https://en.wikipedia.org/wiki/Multiple_%28mathematics%29#Submultiple:~:text=of%20%22a%20being-,a%20unit%20fraction,-of%20b%22%20) of a day with a metric prefix. By changing how a decimal [to🝰](#tod) is measured, we can shift its [decimal separator](https://en.wikipedia.org/wiki/Decimal_separator#:~:text=a%20symbol%20that%20separates%20the%20integer%20part%20from%20the%20fractional%20part%20of%20a%20number) or turn it into an [integer](https://en.wikipedia.org/wiki/Integer#:~:text=the%20number%20zero%20(0)%2C%20a%20positive%20natural%20number%20%281%2C%202%2C%203%2C%20...%29%2C%20or%20the%20negation%20of%20a%20positive%20natural%20number%20%28%E2%88%921%2C%20%E2%88%922%2C%20%E2%88%923%2C%20...%29). The [to🝰](#tod) along the y-axis of the area chart are integers because they have three digits and are measured in milidays.

#### 2 Epochal day aggregate (eda)

To obtain a [to🝰](#tod) from an [ada](#ada), we can [keep the remainder after dividing](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder) by one to isolate the [decimal part](https://en.wikipedia.org/wiki/Fractional_part#:~:text=the%20excess%20beyond%20that%20number%27s%20integer%20part) of the [quotient](https://en.wikipedia.org/wiki/Quotient#:~:text=a%20quantity%20produced%20by%20the%20division%20of%20two%20numbers): [−⌊](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder) 1 = 0.. We can use this same approach to separate a [to🝰](#tod) from an “epochal day aggregate” ([eda](#eda)): −⌊ 1 = 0.. The current [eda](#eda) tells us how many days have passed since the Dec [epoch](https://en.wikipedia.org/wiki/Epoch#:~:text=an%20instant%20in%20time%20chosen%20as%20the%20origin%20of%20a%20particular%20calendar%20era): Year 0 Day 0 [To🝰](#tod) 0.

$$\text{dividend} \href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} \text{modulus} = \text{dividend} - \text{modulus} \times \left\lfloor\dfrac{\text{dividend}}{\text{modulus}}\right\rfloor \tag{2}$$

$$\begin{split}
\text{to🝰} &= \text{ada} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \\
&= \text{eda} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1
\end{split} \tag{3}$$

##### Julian date equation

Similarly, [Julian dates](https://en.wikipedia.org/wiki/Julian_day#:~:text=the%20Julian%20day%20number%20plus%20the%20fraction%20of%20a%20day%20since%20the%20preceding%20noon) track the number of days that have gone by since the beginning of the [Julian period](https://en.wikipedia.org/wiki/Julian_day#:~:text=a%20chronological%20interval%20of%207980%C2%A0years%2C%20derived%20from%20three%20multi%2Dyear%20cycles:%20the%20Indiction%2C%20Solar%2C%20and%20Lunar%20cycles). We can produce a Zone 5 [to🝰](#tod) from a [Julian date](https://en.wikipedia.org/wiki/Julian_day#:~:text=the%20Julian%20day%20number%20plus%20the%20fraction%20of%20a%20day%20since%20the%20preceding%20noon) simply by keeping the remainder after dividing by one. If we want a Zone 0 [to🝰](#tod) instead, we should add 5 [d🝰](#dd) to the Julian date, divide the sum by one, and then keep the remainder, as in [Equation 4](#eq-juliantod) below.

$$\text{to🝰} = (\text{julian} + 0.5) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \tag{4}$$

##### UNIX time equation

[UNIX time](https://en.wikipedia.org/wiki/Unix_time#:~:text=the%20number%20of%20non%2Dleap%20seconds%20that%20have%20elapsed%20since%2000%3A00%3A00%20UTC%20on%201%C2%A0January%201970%2C%20the%20Unix%20epoch) counts [International System of Units](https://en.wikipedia.org/wiki/International_System_of_Units#:~:text=the%20world%27s%20most%20widely%20used%20system%20of%20measurement) ([SI](https://maptv.github.io/dec/time/#si)) seconds ([sis](#sis)) since the [UNIX epoch](https://en.wikipedia.org/wiki/Unix_time#:~:text=00%3A00%3A00%20UTC%20on%201%C2%A0January%201970). Dec [seconds](https://en.wikipedia.org/wiki/Second#:~:text=a%20unit%20of%20time%20derived%20from%20the%20division%20of%20the%20day) ([s](#s)) are 4% shorter than [sis](#sis) and the Dec epoch is exactly [719468](https://howardhinnant.github.io/date_algorithms.html#civil_from_days:~:text=I%27ve%20also%20subtracted-,719468,-from%20this%20final) days before the UNIX epoch. To get the [to🝰](#tod) in Zone 0, we can divide UNIX time by the [number of sis in one day](https://en.wikipedia.org/wiki/Day#:~:text=average%2C%20this%20is-,24%20hours%20(86%2C400%20seconds),-.%20As%20a%20day) to convert from sis to days, divide by one, and then keep the remainder, as in [Equation 5](#eq-unixtod) below.

$$\text{to🝰} = \text{unix} / 86400 \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \tag{5}$$

#### 3 Hour minute second (hms)

According to Dec, there are 10 decidays ([d🝰](#dd)), 25 [hours](https://en.wikipedia.org/wiki/Hour#:~:text=contemporarily%20as%20exactly-,3%2C600%20seconds,-.%20There%20are%2060) ([🝮](#h)), 100 centidays ([c🝰](#cd)), 1000 milidays ([m🝰](#md)), 1500 [minutes](https://en.wikipedia.org/wiki/Minute#:~:text=a%20unit%20of%20time%20defined%20as%20equal%20to%2060%20seconds) ([′](#m)), 90000 [seconds](https://en.wikipedia.org/wiki/Second#:~:text=a%20unit%20of%20time%20derived%20from%20the%20division%20of%20the%20day) ([s](#s)), 10000 alpidays ([a🝰](#ad)), or 100000 lilidays or beats ([l🝰](#ld)) in 1 day ([🝰](#d)). Whereas [eda](#eda), UNIX times, and Julian dates are each like a date and a time combined into one number, an [hms](https://maptv.github.io/dec/time/#hms) triplet is like a [to🝰](#tod) that is split into three numbers.

A six-digit [to🝰](#tod) can summarized as [đ](#dt)[ȼ](#ct)[₥](#mt)[ⱥ](#a)[ł](#l), where .

[Equation 6](#eq-dechms) below combines [🝮](#h), [′](#m), and [s](#s) into a [to🝰](#tod).

$$\text{to🝰} = \dfrac{\text{hod}}{25} + \dfrac{\text{moh}}{1500} + \dfrac{\text{som}}{90000} \tag{6}$$

Equations [6](#eq-dechms) and [7](#eq-utchms) below both create a [to🝰](#tod) by summing the three components of an [hms](#hms) triplet after transforming them into fractional days. [Equation 6](#eq-dechms) is for Dec [hms](#hms) triplets and [Equation 7](#eq-utchms) is for [Coordinated Universal Time](https://en.wikipedia.org/wiki/Coordinated_Universal_Time#:~:text=the%20primary%20time%20standard%20globally%20used%20to%20regulate%20clocks%20and%20time) ([UTC](#utc)) [hms](#hms) triplets. The [computer programming](https://en.wikipedia.org/wiki/Computer_programming#:~:text=the%20composition%20of%20sequences%20of%20instructions%2C%20called%20programs%2C%20that%20computers%20can%20follow%20to%20perform%20tasks) [code](https://en.wikipedia.org/wiki/Source_code#:~:text=human%20readable%20plain%20text%20that%20eventually%20results%20in%20controlling%20the%20behavior%20of%20a%20computer) in the [tabset panel](https://quarto.org/docs/interactive/layout.html#tabset-panel) below obtains [to🝰](#tod) using Equations [5](#eq-unixtod) and [7](#eq-utchms).

$$\text{to🝰} = \dfrac{\text{𐆒}}{24} + \dfrac{\text{bem}}{1440} + \dfrac{\text{sis}}{86400} \tag{7}$$

## Julia

``` julia
using Dates
hms = now(UTC)
```

    2026-12-26T17:45:28.567

``` julia
hour(hms) / 24 +
minute(hms) / 1440 +
second(hms) / 86400 +
millisecond(hms) / 864e5
```

    0.7399139699074074

``` julia
datetime2unix(hms) / 86400 % 1
```

    0.7399139699045918

## Observable JavaScript

``` js
hms = new Date();
hms.getUTCHours() / 24 +
hms.getUTCMinutes() / 1440 +
hms.getUTCSeconds() / 86400 +
hms.getUTCMilliseconds() / 864e5;
```

``` js
hms.getTime() / 864e5 % 1;
```

## Python

``` python
from datetime import datetime, timezone
hms = datetime.now(timezone.utc)
hms.hour / 24 + \
hms.minute / 1440 + \
hms.second / 86400 + \
hms.microsecond / 864e8
```

    0.7399225567708333

``` python
hms.timestamp() / 86400 % 1
```

    0.7399225567678513

## R

``` downlit
hms <- as.POSIXlt(Sys.time(), tz = "UTC")
hms$hour / 24 +
hms$min / 1440 +
hms$sec / 86400
```

    [1] 0.7399227

``` downlit
(as.numeric(as.POSIXct(hms)) / 86400) %% 1
```

    [1] 0.7399227

##### Hour of day (hod)

Equations [8](#eq-dsisa) to [12](#eq-sisom) below convert UNIX time or a Zone 0 [to🝰](#tod) into the three components of an [hms](#hms) triplet: the “hour of day” ([hod](#hod)), “minute of hour” ([moh](#moh)), and “SI second of minute” ([sisom](#sisom)), using a “daily SI second aggregate” ([dsisa](#dsisa)) and “hourly SI second aggregate” ([hsisa](#hsisa)). While both count seconds, [dsisa](#dsisa) start at midnight ([To🝰](#tod) 0) and [hsisa](#hsisa) begin at the [top of the hour](https://en.wiktionary.org/wiki/top_of_the_hour).

$$\begin{split}
\text{dsisa} & = \text{to🝰} \times 86400 \\
& = \text{unix} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}  86400
\end{split}
\tag{8}$$ $$\text{hsisa} = \text{dsisa} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}  3600
\tag{9}$$ $$\text{hod} = \lfloor \text{dsisa} / 3600 \rfloor
\tag{10}$$ $$\text{moh} = \lfloor \text{hsisa} / 60 \rfloor
\tag{11}$$ $$\text{sisom} = \lfloor \text{hsisa} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}  60 \rfloor
\tag{12}$$

## Julia

``` julia
using Dates
dsisa = datetime2unix(now(UTC)) / 86400 % 1 * 86400
```

    63929.38999996986

``` julia
hsisa = dsisa % 3600
```

    2729.3899999698624

``` julia
map(x -> floor(Int, x), (dsisa / 3600, hsisa / 60, hsisa % 60))
```

    (17, 45, 29)

## Observable JavaScript

``` js
dsisa = Date.now() / 864e5 % 1 * 86400;
hsisa = dsisa % 3600;
[dsisa / 3600, hsisa / 60, hsisa % 60].map(Math.floor)
```

## Python

``` python
from datetime import datetime, timezone
dsisa = datetime.now(timezone.utc).timestamp() / 86400 % 1 * 86400
hsisa = dsisa % 3600
tuple(map(int, [dsisa // 3600, hsisa // 60, hsisa % 60 // 1]))
```

    (17, 45, 29)

## R

``` downlit
dsisa <- (as.numeric(as.POSIXct(Sys.time())) / 86400) %% 1 * 86400
hsisa <- dsisa %% 3600
sapply(c(dsisa %/% 3600, hsisa %/% 60, hsisa %% 60), as.integer)
```

    [1] 17 45 29

#### 4 Universal time offset (uto)

The [Global Positioning System](https://en.wikipedia.org/wiki/Global_Positioning_System#:~:text=a%20satellite%2Dbased%20hyperbolic%20navigation%20system), [BeiDou](https://en.wikipedia.org/wiki/BeiDou#:~:text=a%20satellite%2Dbased%20radio%20navigation%20system), and [Galileo](https://en.wikipedia.org/wiki/Galileo_(satellite_navigation)#:~:text=a%20global%20navigation%20satellite%20system%20(GNSS)%20created%20by%20the%20European%20Union) [global navigation satellite systems](https://en.wikipedia.org/wiki/Satellite_navigation#:~:text=a%20satellite%20navigation%20system%20with%20global%20coverage) along with most — if not all — [programming languages](https://en.wikipedia.org/wiki/Programming_language#:~:text=a%20system%20of%20notation%20for%20writing%20source%20code%20such%20as%20used%20to%20produce%20a%20computer%20program) do not account for [leap seconds](https://en.wikipedia.org/wiki/Leap_second#:~:text=one%2Dsecond%20adjustment), which appears to be for the best given that leap seconds [can cause problems](https://www.nist.gov/pml/time-and-frequency-division/leap-seconds-faqs#:~:text=detriments%20to%20adding%20leap%20seconds) and will be abolished no later than [2027+080](https://www.bipm.org/en/cgpm-2026/resolution-5#:~:text=become%20effective%20on-,20%C2%A0May%C2%A02027,-%2C) according to the [International Bureau of Weights and Measures](https://en.wikipedia.org/wiki/International_Bureau_of_Weights_and_Measures#:~:text=an%20intergovernmental%20organisation%20(IGO)%2C%20through%20which%20its%2067%20member%2Dstates%20act%20on%20measurement%20standards).

On or before the deadline to abolish leap seconds, the tolerance for disagreement between [UTC](#utc) and [Universal Time](https://en.wikipedia.org/wiki/Universal_Time#Versions:~:text=a%20time%20standard%20based%20on%20Earth%27s%20rotation) ([UT](#ut)) will increase from [0.9375 seconds](https://en.wikipedia.org/wiki/Leap_second#:~:text=a%20maximum%20permitted%20variance%20of%20%C2%B10.9%20seconds) ([s](#s)) to [3750](https://www.bipm.org/en/cgpm-2026/resolution-5#:~:text=UTC%7C%20will%20be-,3%C2%A0600%C2%A0seconds,-(1%C2%A0hour)%2C%20ensuring) [s](#s). Since 1972+122, only [27](https://en.wikipedia.org/wiki/Leap_second#:~:text=27%20leap%20seconds%20have%20been%20added%20to%20UTC) leap seconds have been inserted, which is 0.75% of 3750 [s](#s), and at this rate it will take over five millennia for the disparity between [UT](#ut) and [UTC](#utc) to reach 3750 [s](#s).

Instead of leap seconds, Dec matches [UT](#ut) using a “[universal time](https://en.wikipedia.org/wiki/Universal_Time#:~:text=a%20time%20standard%20based%20on%20Earth%27s%20rotation) [offset](https://en.wikipedia.org/wiki/UTC_offset#:~:text=the%20difference%20in%20hours%20and%20minutes%20between%20Coordinated%20Universal%20Time%20(UTC)%20and%20the%20standard%20time%20at%20a%20particular%20place)” ([uto](#uto)). With the [leap second insertion dates](https://en.wikipedia.org/wiki/Leap_second#:~:text=Announced%20leap%20seconds%20to%20date) provided by the [International Earth Rotation and Reference Systems Service](https://en.wikipedia.org/wiki/International_Earth_Rotation_and_Reference_Systems_Service#:~:text=the%20body%20responsible%20for%20maintaining%20global%20time%20and%20reference%20frame%20standards), we can approximate the [uto](#uto) that yields [UT](#ut) when added to the Zone 0 [to🝰](#tod) on the [Dec date](../../dec/date) chosen by the [range](https://observablehq.com/framework/inputs/range)🎚️inputs below: / 8640 = / 90000 = .

#### 5 Second interval difference (sid)

The equation above divides leap seconds by the number of [sis](#sis) or deciseconds ([ds](#ds)) in a deciday ([d🝰](#dd)): 8640 [sis](#sis) = 90000 [ds](#ds) = 1 [d🝰](#dd). To avoid [repeating decimals](https://en.wikipedia.org/wiki/Repeating_decimal#:~:text=the%20same%20sequence%20of%20digits%20is%20repeated%20forever) when turning [sis](#sis) into [ds](#ds), we can display the result as a fraction such as or put a Dec [quadravigesimal](https://en.wikipedia.org/wiki/List_of_numeral_systems#:~:text=24-,Quadravigesimal,-%5B48%5D) (base24) digit in place of the ones digit and decimal part of the [ds](#ds): = × 10 + / 2.4.

Known as a “second interval difference” ([sid](#sid)), the base24 ([b24](#b24)) character at the end of is a letter of the [Greek alphabet](https://en.wikipedia.org/wiki/Greek_alphabet#:~:text=the%20writing%20system%20used%20for%20the%20Greek%20language). To display [sis](#sis) in [ds](#ds), we can concatenate the integer part of the [s](#s) we obtain from [Equation 13](#eq-sis) with the [b24](#b24) representation of the [sid](#sid) we get from [Equation 14](#eq-sid). The table beneath these equations lists [base10](https://en.wikipedia.org/wiki/Decimal#:~:text=a%20numeral%20system%20that%20uses%20ten%20as%20its%20radix%20%28base%29) ([b10](#b10)) and [b24](#b24) equivalents.

$$\text{s} = \dfrac{\text{ds}}{10} = \dfrac{\text{sis}}{0.96}
\tag{13}$$ $$\begin{split}
\text{sid} &= \text{sis} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 24\\
&= (\text{s} - \text{sis}) \times 24 \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 24
\end{split}
\tag{14}$$

##### Base24

| [b10](#b10) | [b24](#b24) | [b10](#b10) | [b24](#b24) | [b10](#b10) | [b24](#b24) | [b10](#b10) | [b24](#b24) |
|----|----|----|----|----|----|----|----|
| 0 | α | 6 | η | 12 | ν | 18 | τ |
| 1 | β | 7 | θ | 13 | ξ | 19 | υ |
| 2 | γ | 8 | ι | 14 | ο | 20 | φ |
| 3 | δ | 9 | κ | 15 | π | 21 | χ |
| 4 | ε | 10 | λ | 16 | ρ | 22 | ψ |
| 5 | ζ | 11 | μ | 17 | σ | 23 | ω |

| [b10](#b10) | [b24](#b24) | [b10](#b10) | [b24](#b24) |
|-------------|-------------|-------------|-------------|
| 0           | α           | 12          | ν           |
| 1           | β           | 13          | ξ           |
| 2           | γ           | 14          | ο           |
| 3           | δ           | 15          | π           |
| 4           | ε           | 16          | ρ           |
| 5           | ζ           | 17          | σ           |
| 6           | η           | 18          | τ           |
| 7           | θ           | 19          | υ           |
| 8           | ι           | 20          | φ           |
| 9           | κ           | 21          | χ           |
| 10          | λ           | 22          | ψ           |
| 11          | μ           | 23          | ω           |

| [b10](#b10) | [b24](#b24) |
|-------------|-------------|
| 0           | α           |
| 1           | β           |
| 2           | γ           |
| 3           | δ           |
| 4           | ε           |
| 5           | ζ           |
| 6           | η           |
| 7           | θ           |
| 8           | ι           |
| 9           | κ           |
| 10          | λ           |
| 11          | μ           |
| 12          | ν           |
| 13          | ξ           |
| 14          | ο           |
| 15          | π           |
| 16          | ρ           |
| 17          | σ           |
| 18          | τ           |
| 19          | υ           |
| 20          | φ           |
| 21          | χ           |
| 22          | ψ           |
| 23          | ω           |

Table 1

##### Base9

Whereas [b24](#b24) is like glue that allows us to combine [s](#s) and [sid](#sid), Dec [nonary](https://en.wikipedia.org/wiki/Ternary_numeral_system#Compact_ternary_representation:_base_9_and_27:~:text=base%209%2C%20each%20digit%20is%20two%20ternary%20digits) (base9) enables us to append [s](#s) to a [to🝰](#tod). The table below shows the [astronomical symbols](https://en.wikipedia.org/wiki/Astronomical_symbol#:~:text=symbols%20used%20to%20represent%20astronomical%20objects) used by Dec for base9 ([b9](#b9)). When we replace the alpiday ([a🝰](#ad)) digit in a [b10](#b10) [to🝰](#tod) with a [b9](#b9) digit, the [b9](#b9) digit counts tens of [s](#s) instead of [a🝰](#ad) and the next digit tracks [s](#s) instead of beats ([l🝰](#ld)).

| [b10](#b10) | [b9](#b9) | [b10](#b10) | [b9](#b9) | [b10](#b10) | [b9](#b9) |
|-------------|-----------|-------------|-----------|-------------|-----------|
| 0           | ☉         | 3           | ♁         | 6           | ♄         |
| 1           | ☿         | 4           | ♂         | 7           | ♅         |
| 2           | ♀         | 5           | ♃         | 8           | ♆         |

| [b10](#b10) | [b9](#b9) |
|-------------|-----------|
| 0           | ☉         |
| 1           | ☿         |
| 2           | ♀         |
| 3           | ♁         |
| 4           | ♂         |
| 5           | ♃         |
| 6           | ♄         |
| 7           | ♅         |
| 8           | ♆         |

Table 2

A [to🝰](#tod) with four [b10](#b10) digits, one [b9](#b9), and one [b24](#b24) digit can match the time represented by any [hms](#hms) triplet, because the product of the bases of its digits is evenly divisible by the number of [sis](#sis) in a day: 10000 × 9 × 24 / 86400 = 2160000 / 86400 = 25. For [hod](#hod), one [b24](#b24) digit is sufficient. The [hms](#hms) triplet selected by the range inputs below corresponds to [Hod](#hod) and [To🝰](#tod) .

In [Table 3](#tbl-time) below, the quotidie ([q](#q)) column shows how many multiples of the unit in each row can fit into one day and the [m🝰](#md) column uses endings called Dec terminators to transform the fraction of a day that each unit represents from a repeating decimal into a [terminating decimal](https://en.wikipedia.org/wiki/Repeating_decimal#:~:text=a%20finite%20number%20of%20nonzero%20digits). The [b9](#b9) digit in the terminators in [Table 3](#tbl-time) represents 6 dekaseconds ([Ds](#Ds)): 6 / 9 = 0.♄.

| Time units     | [q](#q) | [m🝰](#md) |
|----------------|--------:|:----------|
| [𐆒](#semuncia) |      24 | 41.♄      |
| [🝮](#h)        |      25 | 40        |
| [bem](#bem)    |    1440 |  0.♄η     |
| [′](#m)        |    1500 |  0.♄      |
| [sis](#sis)    |   86400 |  0.0☿β    |
| [s](#s)        |   90000 |  0.0☿     |

Table 3

##### Base25 and base6

Whereas semuncia ([𐆒](#semuncia)), “Birunian equinoctial minutes” ([bem](#bem)), and [sis](#sis) divide a day into 24, 1440, and 86400 parts, hours ([🝮](#h)), minutes ([′](#m)), and [s](#s) divide a day into 25, 1500, and 90000 parts, as described in the [Dec article](../../dec#sec-hms). One [🝮](#h) is 40 [m🝰](#md), 60 [′](#m), or 3600 [s](#s), one [′](#m) is 60 [s](#s), and one [m🝰](#md) is 90 [s](#s). Dec writes the hour as one [pentavigesimal](https://en.wikipedia.org/wiki/List_of_numeral_systems#Standard_positional_numeral_systems) (base25) digit, which is a letter of the [Ogham](https://en.wikipedia.org/wiki/Ogham) alphabet, as shown in [Table 4](#tbl-b25) below. Zero-based base25 ([b25](#b25)) digits use the Ogham space mark ( ) for 0, whereas one-based [b25](#b25) digits use ᚙ for 25 instead, like a 12-hour clock that shows 12 instead of 0.

| [b10](#b10) | [b25](#b25) | [b10](#b10) | [b25](#b25) | [b10](#b10) | [b25](#b25) |
|-------------|-------------|-------------|-------------|-------------|-------------|
| 0           |             | 9           | ᚉ           | 18          | ᚒ           |
| 1           | ᚁ           | 10          | ᚊ           | 19          | ᚓ           |
| 2           | ᚂ           | 11          | ᚋ           | 20          | ᚔ           |
| 3           | ᚃ           | 12          | ᚌ           | 21          | ᚕ           |
| 4           | ᚄ           | 13          | ᚍ           | 22          | ᚖ           |
| 5           | ᚅ           | 14          | ᚎ           | 23          | ᚗ           |
| 6           | ᚆ           | 15          | ᚏ           | 24          | ᚘ           |
| 7           | ᚇ           | 16          | ᚐ           | 25          | ᚙ           |
| 8           | ᚈ           | 17          | ᚑ           |             |             |

| [b10](#b10) | [b25](#b25) | [b10](#b10) | [b25](#b25) |
|-------------|-------------|-------------|-------------|
| 0           |             | 13          | ᚍ           |
| 1           | ᚁ           | 14          | ᚎ           |
| 2           | ᚂ           | 15          | ᚏ           |
| 3           | ᚃ           | 16          | ᚐ           |
| 4           | ᚄ           | 17          | ᚑ           |
| 5           | ᚅ           | 18          | ᚒ           |
| 6           | ᚆ           | 19          | ᚓ           |
| 7           | ᚇ           | 20          | ᚔ           |
| 8           | ᚈ           | 21          | ᚕ           |
| 9           | ᚉ           | 22          | ᚖ           |
| 10          | ᚊ           | 23          | ᚗ           |
| 11          | ᚋ           | 24          | ᚘ           |
| 12          | ᚌ           | 25          | ᚙ           |

Table 4

Dec writes the minute and second as one [senary](https://en.wikipedia.org/wiki/Senary) (base6) digit followed by one [b10](#b10) digit. The base6 ([b6](#b6)) digits are [counting rods](https://en.wikipedia.org/wiki/Counting_rods), and the number of horizontal strokes in each rod is its value, as shown in [Table 5](#tbl-b6) below.

| [b10](#b10) | [b6](#b6) | [b10](#b10) | [b6](#b6) | [b10](#b10) | [b6](#b6) |
|-------------|-----------|-------------|-----------|-------------|-----------|
| 0           | 𝍠         | 2           | 𝍯         | 4           | 𝍱         |
| 1           | 𝍮         | 3           | 𝍰         | 5           | 𝍭         |

| [b10](#b10) | [b6](#b6) |
|-------------|-----------|
| 0           | 𝍠         |
| 1           | 𝍮         |
| 2           | 𝍯         |
| 3           | 𝍰         |
| 4           | 𝍱         |
| 5           | 𝍭         |

Table 5

Since the place value of each digit is the place value of the digit to its left divided by its own base, a hour minute second is a [to🝰](#tod) written with one [b25](#b25), two [b6](#b6), and two [b10](#b10) digits, plus one [b24](#b24) [sid](#sid) digit when it does not land on a whole [s](#s). When expressed as a Dec [hms](#hms) triplet, the current [to🝰](#tod) in the Dec time zone selected by the “Offset” range input below is or .

Rather than use a terminator as in [Table 3](#tbl-time), Dec expresses one [𐆒](#semuncia) in [d🝰](#dd) as a single [b24](#b24) digit: 0.41♄ = β. If we add β [d🝰](#dd) to the Zone 0 [to🝰](#tod), we get the [to🝰](#tod) associated with the [UTC+1 offset](https://en.wikipedia.org/wiki/UTC%2B01:00#:~:text=a%20time%20offset%20from%20UTC%20of%20%2B01%3A00): 0. + β / 10 = 0.. Currently, the Zone 0 Dec time is −0 and the UTC+1 Dec time is −β. Dec times consist of a [to🝰](#tod), a minus sign (−), and an offset.

#### 6 Coordinated Universal Time

There are 12 [UTC](#utc) offsets that become terminating decimals after being converted from hours to days and therefore could be displayed in either [b10](#b10) or [b24](#b24). Although it has only ten time zones, Dec can express any [UTC](#utc) offset using one or two non-negative [b24](#b24) digits. There are 27 [UTC](#utc) offsets that require only one [b24](#b24) digit and 11 that need two [b24](#b24) digits.

##### Longitudinal hemisphere zones

Out of the [38](https://en.wikipedia.org/wiki/List_of_UTC_offsets) [UTC](#utc) offsets, 14 are negative (\<[UTC](#utc)) and 24 are non-negative (≥[UTC](#utc)). The [UTC](#utc) time zone with [the most negative offset](https://en.wikipedia.org/wiki/UTC%E2%88%9212:00#:~:text=a%20nautical%20time%20zone%20comprising%20the%20high%20seas%20between%20180%C2%B0%20and%20172%C2%B030%E2%80%B2W%20longitude) is completely uninhabited. The bar chart below visualizes the population of each [UTC](#utc) time zone based on 2020 [Socioeconomic Data and Applications Center](https://www.earthdata.nasa.gov/centers/sedac-daac) data. The vast majority of all people live in [UTC](#utc) time zones with ≥[UTC](#utc) offsets.

Negative [UTC](#utc) offsets only exist in [the Americas](https://en.wikipedia.org/wiki/Americas#:~:text=a%20landmass%20comprising%20the%20totality%20of%20North%20America%20and%20South%20America) and islands in the [Atlantic](https://en.wikipedia.org/wiki/List_of_islands_in_the_Atlantic_Ocean) and [Pacific](https://en.wikipedia.org/wiki/List_of_islands_in_the_Pacific_Ocean) Oceans. Therefore, the bar chart above is essentially comparing the populations of the Americas and the rest of the world. According to 2021 [United Nations Department of Economic and Social Affairs](https://en.wikipedia.org/wiki/United_Nations_Department_of_Economic_and_Social_Affairs#:~:text=part%20of%20the%20United%20Nations%20Secretariat) data, roughly 1 billion out of a total of almost 8 billion people live in the Americas.

Dec forbids the association of dates with negative offsets. Therefore, Dec will add 10 [d🝰](#dd) to any negative offset and add one day to the date associated with that offset. Negative offset handling has no effect on the [to🝰](#tod) or the conversion of an [hms](#hms) triplet to a [to🝰](#tod) and is typically only necessary after a “year month day” ([y🝱d](#ymd)) triplet is converted into a Dec date.

If we do not know whether Day 364 belongs to a common or leap year, adding one day to it yields either Day 0 or Day 365 and this uncertainty is expressed as a [multiplication sign](https://en.wikipedia.org/wiki/Multiplication_sign) over the last digit of 365̽. The sign hints that 365̽ is short for 365×`leap`, where 365̽ is either 365 if `leap` is 1 or 0 if `leap` is 0. We can find `leap` by passing any year ([y](#y)) to [Equation 15](#eq-leap) below.

$$\text{leap}=\begin{cases}
  1&{\begin{aligned}
    &\text{ if } (\text{y} + 1)\href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} \ \ \ \ 4=0\\
    &\href{https://en.wikipedia.org/wiki/Logical_conjunction}{\land}(\text{y} + 1)\href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} 100\neq0\\
    &\href{https://en.wikipedia.org/wiki/Logical_disjunction}{\lor}(\text{y} + 1)\href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} 400=0\end{aligned}}\\\\
  0&{\text{ otherwise}}\end{cases}
\tag{15}$$

#### 7 Day of week (🝰oW)

Adding one day to the [🝰oy](#doy) has no effect on the [to🝰](#tod), but it increments the [🝰o🝱](#dom) and “day of week” ([🝰oW](#dow)). Dec meets the expectations of [Gregorian calendar](https://en.wikipedia.org/wiki/Gregorian_calendar#:~:text=the%20calendar%20currently%20used%20in%20most%20parts%20of%20the%20world) users who live in [UTC](#utc) time zones with negative offsets by essentially deriving the previous [🝰o🝱](#dom) or [🝰oW](#dow) from the current [🝰oy](#doy) if a location in the Americas is provided without an offset or with a negative offset.

#### 8 Time zone offset (tzo)

In Dec, “time zone offsets” ([tzo](#tzo)) are derived solely from longitude. Dec measures [longitude](https://en.wikipedia.org/wiki/Longitude#:~:text=denoted%20by%20the%20Greek%20letter%20lambda) in [wěi](https://en.wiktionary.org/wiki/%E7%B7%AF#:~:text=(geography)-,latitude,-coordinate%20terms%C2%A0%E2%96%B2) ([w](#w)), or submultiples thereof, such as liliwěi ([lw](#l)). If we travel East or West until we reach our starting point, we will cover 1 [w](#w) or 10⁵ [lw](#l). A [tzo](#tzo) is essentially a deciwěi ([dw](#dw)) longitude that became a single-digit [b10](#b10) integer via [truncation](https://en.wikipedia.org/wiki/Truncation#Truncation_and_floor_function:~:text=truncation%20is%20limiting%20the%20number%20of%20digits%20right%20of%20the%20decimal%20point) or [flooring](https://en.wikipedia.org/wiki/Floor_and_ceiling_functions#:~:text=takes%20as%20input%20a%20real%20number%20x%2C%20and%20gives%20as%20output%20the%20greatest%20integer%20less%20than%20or%20equal%20to%20x): ⌊ / 100⌋ = .

The range input above selects a miliwěi ([mw](#mw)) longitude and the [interval](https://observablehq.com/@mootari/range-slider) input beneath it determines the start and end of “[daylight saving time](https://en.wikipedia.org/wiki/Daylight_saving_time#:~:text=the%20practice%20of%20advancing%20clocks)” ([dst](#dst)) by selecting the “[dst](#dst) initiation [🝰oy](#doy)” ([did](#did)), which is the last [🝰oy](#doy) before [dst](#dst), and the “[dst](#dst) expiration [🝰oy](#doy)” ([ded](#ded)), which is the first [🝰oy](#doy) after [dst](#dst). Dec represents [dst](#dst) by appending a minus sign, and [square brackets](https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise) that contain an [inequality](https://en.wikipedia.org/wiki/Inequality_%28mathematics%29#:~:text=a%20non%2Dequal%20comparison%20between%20two%20numbers%20or%20other%20mathematical%20expressions) to an a [tzo](#tzo), : [tzo](#tzo)−\[[did](#did)\<[🝰oy](#doy)\<[ded](#ded)\].

where [🝰oy](#doy) is the current [🝰oy](#doy) associated with the [tzo](#tzo) to which we are applying [dst](#dst): .

When we combine with the current tod-tzo Dec time with the is if the inequality is true or if the inequality is false, based on the selections above: .

fall back 🝰oy (fbd)

[tzo](#tzo) selected above: , the [tzo](#tzo) adjusted by : [dst](#dst), and the unadjusted [tzo](#tzo) and the [dst](#dst) expression: .

Together, the square brackets and the inequality represent either zero if the inequality is false or one if the inequality is true: 1 = \[true\]; 0 = \[false\].

with is based , on the selections above either with the adjusted [tzo](#tzo): , or with the unadjusted [tzo](#tzo) and the [dst](#dst):

☿ in [b9](#b9), 1 in [b10](#b10), β in [b24](#b24) true bracket is β and a false one is α. In general, the Iverson bracket always matches the base of the offset that it adjusts. refers to intervals as spans and the terms minuend and subtrahend instead of start and end.

For example, if we want our [tzo](#tzo) to change from 8 gains 1 [d🝰](#dd) from Day 8 to Day 245 can be written as 8−\[7246\], which currently . Hour offsets work the same way: 500−υ−\[7\<257\<245\] is 500−υ when the inequality is false and 541−υ−β = 541−φ when it is true, which matches the shift from UTC−5 to UTC−4 in the eastern United States.

If we want the [tzo](#tzo) selected above to change from to in between Day 7 and Day 245, we can express it as −\[7245\]. If the [inequality](https://en.wikipedia.org/wiki/Inequality_%28mathematics%29#:~:text=a%20non%2Dequal%20comparison%20between%20two%20numbers%20or%20other%20mathematical%20expressions) is true, inside the [Iverson bracket](https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=1%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise) The current using this adjusted [tzo](#tzo) is , because the [inequality](https://en.wikipedia.org/wiki/Inequality_%28mathematics%29#:~:text=a%20non%2Dequal%20comparison%20between%20two%20numbers%20or%20other%20mathematical%20expressions) inside the [Iverson bracket](https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=1%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise) is . Instead of a [tzo](#tzo), we can use a different offset 500−υ−\[7\<257\<245\] is 500−υ when the inequality is false and 541−υ−β = 541−φ when it is true, which matches the shift from UTC−5 to UTC−4 in the eastern United States.

#### 9 Daylight saving time

Although Dec time zones never change their respective [tzo](#tzo), Dec can express [daylight saving time](https://en.wikipedia.org/wiki/Daylight_saving_time#:~:text=the%20practice%20of%20advancing%20clocks) using the [Iverson bracket](https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise). In [b10](#b10), an Iverson bracket evaluates to one if the inequality inside it is true and zero otherwise. In [b24](#b24), a true bracket is β and a false one is α. In general, the Iverson bracket always matches the base of the offset that it adjusts.

The [Equator](https://en.wikipedia.org/wiki/Equator#:~:text=the%20circle%20of%20latitude%20that%20divides%20Earth%20into%20the%20Northern%20and%20Southern%20Hemispheres) is approximately (~) 1 orth ([o](#o)) or ~10⁵ magnazem ([Mz](#Mz)) long. Near the Equator, a longitude that has a [precision](https://en.wikipedia.org/wiki/Decimal_degrees#Precision) of 0.1 hauhiwěi ([hw](#hw)) is accurate to within ~0.1 hauhiorth ([ho](#ho)), ~10 “zone equatorial meters” (zem), or 4 [meters](https://en.wikipedia.org/wiki/Metre#Definition:~:text=the%20base%20unit%20of%20length%20in%20the%20International%20System%20of%20Units), which is about the width of a [U-shaped living room layout](https://www.dimensions.com/collection/living-room-layouts) or the length of a typical [subcompact car](https://www.dimensions.com/collection/subcompact-cars-b-segment).

For precise [geopositioning](https://en.wikipedia.org/wiki/Geopositioning#:~:text=estimating%20the%20geographic%20position%20of%20an%20object%20or%20a%20person), we may want to express [geographic coordinates](https://en.wikipedia.org/wiki/Geographic_coordinate_system#:~:text=for%20measuring%20and%20communicating%20positions%20directly%20on%20Earth%20as%20latitude%20and%20longitude) in [z](#z), but we are unlikely to need [s](#s) or [l🝰](#ld) when displaying the [solar time](https://en.wikipedia.org/wiki/Solar_time#:~:text=a%20calculation%20of%20the%20passage%20of%20time%20based%20on%20the%20position%20of%20the%20Sun%20in%20the%20sky) or estimates of what the [to🝰](#tod) will be when the Sun rises, reaches its [highest point of the day](https://en.m.wikipedia.org/wiki/Noon#:~:text=highest%20position%20above%20the%20horizon), or sets. By default, Dec uses [m🝰](#md) precision to display a solar time and the “solar time offset” ([sto](#sto)) used to produce it.

#### 10 Solar time offset (sto)

In Dec, any offset can be called a [sto](#sto) or a [uto](#uto), because there will always be a longitude at which the sum of the given offset and the Zone 0 [to🝰](#tod) will yield solar time or [UT](#ut). In contrast, Dec has only ten [tzo](#tzo), one for each of its ten time zones. Dec translates [UTC](#utc) to Zone 0 and UTC−12 or UTC+12 to Zone 5, but does not categorize any other UTC offset as a [tzo](#tzo).

Dec permits any non-negative offset that is less than one day and can be written with a finite number of [b6](#b6), [b9](#b9), [b10](#b10), [b24](#b24), and [b25](#b25) digits. When a [to🝰](#tod) or an offset does not have a decimal separator, its measurement unit is a submultiple of a day equal to 10^(-[til](#til)) days, where [til](#til) is its “time integer length”, its [level of precision](https://simple.wikipedia.org/wiki/Precision_(numbers)#:~:text=level%20of%20exactness%20in%20a%20number%27s%20digits), or its digit count including any [leading zeros](https://en.wikipedia.org/wiki/Leading_zero#:~:text=any%200%20digit%20that%20comes%20before%20the%20first%20nonzero%20digit).

[Stockholm](https://en.wikipedia.org/wiki/Stockholm#:~:text=the%20capital%20and%20most%20populous%20city%20of%20Sweden), the capital city of [Sweden](https://en.wikipedia.org/wiki/Sweden#:~:text=a%20Nordic%20country%20located%20on%20the%20Scandinavian%20Peninsula%20in%20Northern%20Europe)🇸🇪, is located at ~1 [dw](#dw), almost exactly on the border between Zones 0 and 1. A longitude of 1 [dw](#dw) corresponds to a [sto](#sto) of 05. The [til](#til) of 05 is 2 and therefore its measurement unit is the centiday ([c🝰](#cd)), which is 10⁻² days. We can use a multiplicative [conversion factor](https://en.wikipedia.org/wiki/Conversion_of_units#:~:text=changes%20the%20unit%20without%20changing%20the%20quantity) of 10⁻² to convert [c🝰](#cd) to [🝰](#d): 5 × 10⁻² = 0.05.

#### 11 Cent mil

Dec uses [currency](https://en.wikipedia.org/wiki/Currency#:~:text=a%20standardized%20form%20of%20money%20used%20as%20a%20medium%20of%20exchange) names for [c🝰](#cd): [cent](https://en.wikipedia.org/wiki/Cent#Currency:~:text=a%20one%2Dhundredth%20subdivision%20of%20several%20units%20of%20currency) (ȼ), and [m🝰](#md): \[mil\](https://en.wikipedia.org/wiki/Mill\_(currency) (₥). It refers to [a🝰](#ad) as “alp” ([a](#a)), after अल्पक (alpaka), the Sanskrit word for minute, and alpaki, the Polish for “of an alpaca”, and to [l🝰](#ld) as “beats” ([b](#b)), after heartbeats and musical beats: 1 [a](#a) = 10 [b](#b).

> **WARNING:**
>
> It took me forever and a **tenth of a day** to come up with a pun for Declock⏰. I kept **second**-guessing myself and got really **wound** up, so I decided to take a **beat**. Then, I **zoned** out until it finally **struck** me: it’s about **time**!

#### 12 Mean solar time

Outside of Dec, longitudes are often provided in [Greenwich](https://en.wikipedia.org/wiki/Prime_meridian_&28Greenwich&29#:~:text=a%20geographical%20reference%20line%20that%20passes%20through%20the%20Royal%20Observatory%2C%20Greenwich%2C%20in%20London%2C%20England) [degrees](https://en.wikipedia.org/wiki/Degree_%28angle%29#:~:text=a%20unit%20of%20measurement%20of%20a%20plane%20angle%20in%20which%20one%20full%20rotation%20is%20assigned%20the%20value%20of%20360%20degrees) ([g°](#gdeg)). [Equation 16](#eq-deg2wei) converts [g°](#gdeg) to [w](#w) and [Equation 17](#eq-wei2deg) does the opposite. To obtain a [sto](#sto), we can pass [w](#w) to [Equation 18](#eq-wei2sto) or [g°](#gdeg) to [Equation 19](#eq-deg2sto) below. As shown in [Equation 20](#eq-mst) below, we can sum an [sto](#sto) with the Zone 0 [to🝰](#tod) to get a yearly average of solar time called “[mean solar time](https://en.wikipedia.org/wiki/Solar_time#Mean_solar_time:~:text=it%20follows%20an%20imaginary%20%22mean%20Sun%22%20that%20moves%20along%20the%20celestial%20equator%20at%20a%20constant%20rate%20that%20matches%20the%20real%20Sun%27s%20average%20rate%20over%20the%20year)” ([mst](#mst)).

$$\text{w} = (\text{g}^\circ + 378) / 360 \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \tag{16}$$

$$\text{g}^\circ = (\text{w} + 0.45) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \times 360 - 180 \tag{17}$$

$$\text{sto} = (0.95 + \text{w}) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \tag{18}$$

$$\text{sto} = (\text{g}^\circ + 360) / 360 \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \tag{19}$$

$$\text{mst} = (\text{to🝰} + \text{sto}) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \tag{20}$$

#### 13 Apparent solar time (ast)

If we want to tailor our solar time calculations to a specific [ada](#ada) instead of an average for the entire year, we can calculate “[apparent solar time](https://en.wikipedia.org/wiki/Solar_time#Apparent_solar_time:~:text=the%20apparent%20motion%20of%20the%20actual%20Sun)” ([ast](#ast)) by summing [mst](#mst) with the “[equation of time](https://en.wikipedia.org/wiki/Equation_of_time#:~:text=the%20discrepancy%20between%20two%20kinds%20of%20solar%20time)” ([eot](#eot)), as shown in [Equation 21](#eq-ast). Obtaining the [eot](#eot) requires a “time of year” ([toy](#toy)), which is an [ada](#ada) that was converted from days to years as displayed in [Equation 22](#eq-toy).

#### 14 Equation of time (eot)

To obtain a [toy](#toy), we divide an [ada](#ada) by a “solar year length” ([syl](#syl)), which is the number of days in the year. Dec passes the [toy](#toy) directly from [Equation 22](#eq-toy) to the [eot](#eot) function in [Equation 24](#eq-eot) without first multiplying it by 2𝜋 or 𝜏 to convert it from [turns](https://en.wikipedia.org/wiki/Turn_%28angle%29#:~:text=a%20unit%20of%20plane%20angle%20measurement%20equal%20to%202%CF%80%C2%A0radians%2C%20360%C2%A0degrees) ([t](#t)) to [radians](https://en.wikipedia.org/wiki/Radian#:~:text=the%20unit%20of%20angle%20in%20the%20International%20System%20of%20Units) ([rad](#rad)) because the [sin](https://en.wikipedia.org/wiki/Sine_and_cosine#:~:text=the%20ratio%20of%20the%20length%20of%20the%20side%20opposite%20that%20angle%20to%20the%20length%20of%20the%20longest%20side%20of%20the%20triangle) and [cos](https://en.wikipedia.org/wiki/Sine_and_cosine#:~:text=the%20ratio%20of%20the%20length%20of%20the%20adjacent%20leg%20to%20that%20of%20the%20hypotenuse) [trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions#:~:text=functions%20which%20relate%20an%20angle%20of%20a%20right%2Dangled%20triangle%20to%20ratios%20of%20two%20side%20lengths) used by Dec are designed for [t](#t) instead of [rad](#rad).

$$\text{ast} = (0.95 + \text{to🝰} + \text{w} +  \text{eot}) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \tag{21}$$

$$\text{toy} = \text{ada} / \text{syl} \tag{22}$$

$$\text{syl} = \text{leap} + 365 \tag{23}$$

$$\begin{split}
\text{eot} & = \text{a}_0 \\
& + \text{a}_1 \times \text{cos(toy)} \\
& + \text{a}_2 \times \text{sin(toy)} \\
& + \text{a}_3 \times \text{cos(2} \times \text{toy)} \\
& + \text{a}_4 \times \text{sin(2} \times \text{toy)}
\end{split} \tag{24}$$

By comparing the `sincost` and `sincos` functions, the code below demonstrates that using [t](#t) rather than [rad](#rad) can [yield more accurate results](https://en.wikipedia.org/wiki/Sine_and_cosine#:~:text=Representing%20angles%20in%20turns%20or%20half%2Dturns%20has%20accuracy%20advantages). Whereas `sincost` expects to receive [t](#t) and is always correct, `sincos` assumes that it will get [rad](#rad) and generates the slightly incorrect [E notation](https://en.wikipedia.org/wiki/Scientific_notation#E_notation) values below because it cannot produce zero unless its input is zero.

## Julia

``` julia
sincost(x) = sincospi(2 * x)
```

    sincost (generic function with 1 method)

``` julia
sincost(0.25)
```

    (1.0, 0.0)

``` julia
sincost(0.5)
```

    (0.0, -1.0)

``` julia
sincost(0.75)
```

    (-1.0, 0.0)

``` julia
sincost(1)
```

    (0.0, 1.0)

``` julia
sincos(0.25 * 2 * pi)
```

    (1.0, 6.123233995736766e-17)

``` julia
sincos(0.5 * 2 * pi)
```

    (1.2246467991473532e-16, -1.0)

``` julia
sincos(0.75 * 2 * pi)
```

    (-1.0, -1.8369701987210297e-16)

``` julia
sincos(1 * 2 * pi)
```

    (-2.4492935982947064e-16, 1.0)

## Observable JavaScript

``` js
sincospi = require(
  'https://cdn.jsdelivr.net/gh/stdlib-js/math-base-special-sincospi@umd/browser.js'
  )
function sincost(x) {
  return sincospi(2 * x);
}
function sincos(x) {
  return [Math.sin(x), Math.cos(x)]
}
sincost(0.25)
```

``` js
sincost(0.5)
```

``` js
sincost(0.75)
```

``` js
sincost(1)
```

``` js
sincos(0.25 * 2 * Math.PI)
```

``` js
sincos(0.5 * 2 * Math.PI)
```

``` js
sincos(0.75 * 2 * Math.PI)
```

``` js
sincos(1 * 2 * Math.PI)
```

## Python

``` python
from math import cos, sin, pi, cospi, sinpi

def sincost(x):
    x *= 2
    return sinpi(x), cospi(x)

def sincos(x):
    return sin(x), cos(x)

sincost(0.25)
```

    (1.0, 0.0)

``` python
sincost(0.5)
```

    (0.0, -1.0)

``` python
sincost(0.75)
```

    (-1.0, 0.0)

``` python
sincost(1)
```

    (0.0, 1.0)

``` python
sincos(0.25 * 2 * pi)
```

    (1.0, 6.123233995736766e-17)

``` python
sincos(0.5 * 2 * pi)
```

    (1.2246467991473532e-16, -1.0)

``` python
sincos(0.75 * 2 * pi)
```

    (-1.0, -1.8369701987210297e-16)

``` python
sincos(1 * 2 * pi)
```

    (-2.4492935982947064e-16, 1.0)

## R

``` downlit
sincost <- function(x) {
  x <- 2 * x
  c(sinpi(x), cospi(x))
}

sincos <- function(x) {
  c(sin(x), cos(x))
}

sincost(0.25)
```

    [1] 1 0

``` downlit
sincost(0.5)
```

    [1]  0 -1

``` downlit
sincost(0.75)
```

    [1] -1  0

``` downlit
sincost(1)
```

    [1] 0 1

``` downlit
sincos(0.25 * 2 * pi)
```

    [1] 1.000000e+00 6.123234e-17

``` downlit
sincos(0.5 * 2 * pi)
```

    [1]  1.224647e-16 -1.000000e+00

``` downlit
sincos(0.75 * 2 * pi)
```

    [1] -1.00000e+00 -1.83697e-16

``` downlit
sincos(1 * 2 * pi)
```

    [1] -2.449294e-16  1.000000e+00

##### Harmonic model coefficients

The values below are the coefficients of a [harmonic](https://en.wikipedia.org/wiki/Harmonic#:~:text=positive%20integer%20multiple%20of%20the%20fundamental%20frequency) [model](https://en.wikipedia.org/wiki/Statistical_model#:~:text=embodies%20a%20set%20of%20statistical%20assumptions%20concerning%20the%20generation%20of%20sample%20data), adapted from the [National Oceanic and Atmospheric Administration](https://www.noaa.gov) ([NOAA](#noaa)) [General Solar Position Calculations](https://gml.noaa.gov/grad/solcalc/solareqns.PDF). Before [fitting](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.curve_fit.html) the model to [NOAA](#noaa) [yearly solar data](https://gml.noaa.gov/grad/solcalc/calcdetails.html), Dec divides [eot](#eot) values by 1.44 to convert [bem](#bem) to [m🝰](#md), converts [y🝱d](#ymd) triplet dates and [hms](#hms) triplet times into [ada](#ada), and sorts by [ada](#ada).

    {0: 0.0011114386869002235,
     1: -4.155124400404918,
     2: -2.9710873225303756,
     3: -4.635570414590801,
     4: 5.116176940364264}

[Source: Bonus examples](eot-preview.llms.md#cell-eotcoef)

In the [line📈chart](https://en.wikipedia.org/wiki/Line_chart#:~:text=a%20type%20of%20chart%20that%20displays%20information%20as%20a%20series%20of%20data%20points%20called%20%27markers%27%20connected%20by%20straight%20line%20segments) above, the [eot](#eot) values range from -9.8 to 11.4 [m🝰](#md) and the range of [🝰oy](#doy), -365 to 365, represents a common year followed by a leap year. The [absolute value](https://en.wikipedia.org/wiki/Absolute_value#:~:text=non%2Dnegative%29-,magnitude%20of,measured%20without%20regard%20to%20its%20sign,-.%20Namely%2C) of the [eot](#eot) reaches about one centiday ([c🝰](#cd)) on Days 245 and 349, but passes through zero on Days 45, 103, 184, and 299. Therefore, [mst](#mst) and [ast](#ast) are equivalent four times per year.

Apart from transforming an [mst](#mst) into an [ast](#ast), we can also use [eot](#eot) values to more accurately estimate the [to🝰](#tod) of [solar noon](https://en.wikipedia.org/wiki/Noon#:~:text=reaching%20its%20highest%20position%20above%20the%20horizon%20on%20that%20day%20and%20casting%20the%20shortest%20shadow), sunrise, and sunset. [Equation 25](#eq-solarnoon) below creates a [solar noon](https://en.wikipedia.org/wiki/Noon#:~:text=reaching%20its%20highest%20position%20above%20the%20horizon%20on%20that%20day%20and%20casting%20the%20shortest%20shadow) [to🝰](#tod) by keeping only the decimal part of the result of subtracting a [w](#w) longitude and an [eot](#eot) value that is measured in days from the sum of 9.55 and a [tzo](#tzo) that is measured in days.

$$\text{solarnoon} = \left(9.55 + \text{tzo} - \text{w} - \text{eot}\right) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \tag{25}$$

#### 15 Cambridge and Cambridge

To compare the solar noon [to🝰](#tod) in two cities, we can plug the longitude of each city into [Equation 25](#eq-solarnoon) above. If all of the variables other than longitude in [Equation 25](#eq-solarnoon) are set to zero, the resulting solar noon [to🝰](#tod) is almost 5 [d🝰](#dd) for [Cambridge, England](https://en.wikipedia.org/wiki/Cambridge#:~:text=a%20city%20and%20non%2Dmetropolitan%20district%20in%20the%20county%20of%20Cambridgeshire%2C%20England) in the [United Kingdom](https://en.wikipedia.org/wiki/United_Kingdom#:~:text=a%20country%20in%20Northwestern%20Europe) and nearly 7 [d🝰](#dd) for [Cambridge, Massachusetts](https://en.wikipedia.org/wiki/Cambridge,_Massachusetts#:~:text=a%20city%20in%20Middlesex%20County%2C%20Massachusetts%2C%20United%20States) in the [United States](https://en.wikipedia.org/wiki/United_States#:~:text=a%20country%20primarily%20located%20in%20North%20America).

$$4.99635 = (9.55 - 0.050365) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \times 10 \tag{26}$$

$$6.97516 = (9.55 - 0.852484) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \times 10 \tag{27}$$

The two homonymous cities are about two [dw](#dw) apart and therefore will always differ by around 2 [d🝰](#dd) in solar time, regardless of what time zone we use as our frame of reference. England is in Zone 0 and Massachusetts is in Zone 8. From the perspective of Zone 8, solar noon is roughly [To🝰](#tod) 5 in Cambridge, MA and about [To🝰](#tod) 3 in Cambridge, UK.

$$2.99635 = (9.55 + 0.8 - 0.050365) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \times 10 \tag{28}$$

$$4.97516 = (9.55 + 0.8 - 0.852484) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \times 10 \tag{29}$$

#### 16 Light arc whole (law)

The path in the sky that the Sun appears to follow from a sunrise to a sunset is a “light [arc](https://en.wikipedia.org/wiki/Sun_path#:~:text=arc%2Dlike%20path%20that%20the%20Sun%20appears%20to%20follow%20across%20the%20sky) whole” ([law](#law)). Solar noon, the midpoint of a [law](#law), is halfway between sunrise and sunset. A [law](#law) can be evenly split into two “light arc halves” ([lah](#lah)). Whereas [to🝰](#tod) are time points, [law](#law) and [lah](#lah) are durations. The difference between a solar noon [to🝰](#tod) and a [lah](#lah) is a sunrise [to🝰](#tod).

##### Night arc whole (🝯aw)

The Sun continues its path after it disappears below the horizon, moving from sunset to sunrise along a “night arc whole” ([🝯aw](#naw)). Like [conjugate angles](https://en.wikipedia.org/wiki/Angle#:~:text=conjugate%20angles%20sum%20to%20a%20full%20angle), a [law](#law) and a [🝯aw](#naw) form a full circle that represents one day. Likewise, a [lah](#lah) and a “night arc half” ([🝯ah](#nah)) are like two [supplementary angles](https://en.wikipedia.org/wiki/Angle#:~:text=sum%20to%20a%20straight%20angle) that form a semicircle from solar noon to the [🝯aw](#naw) midpoint: [solar midnight](https://en.wikipedia.org/wiki/Midnight#:~:text=the%20time%20opposite%20to%20solar%20noon%2C%20when%20the%20Sun%20is%20closest%20to%20the%20nadir%2C%20and%20the%20night%20is%20equidistant%20from%20dusk%20and%20dawn).

$$\text{law} = \text{lah} \times 2 \tag{30}$$

$$\begin{split}
\text{sunrise}
& = \text{solarmidnight} + \text{🝯ah} \\
& = \text{solarnoon} - \text{lah} \\
& = \text{sunset} - \text{law}
\end{split} \tag{31}$$

$$\begin{split}
\text{sunset}
& = \text{solarmidnight} + \text{🝯ah} + \text{law} \\
& = \text{sunrise} + \text{law} \\
& = \text{solarnoon} + \text{lah} \\
\end{split} \tag{32}$$

$$\text{🝯aw} = \text{🝯ah} \times 2 \tag{33}$$

$$\begin{split}
\text{day}
& = \text{law} + \text{🝯aw} \\
& = (\text{lah} + \text{🝯ah}) \times 2
\end{split} \tag{34}$$

$$\text{🝯ah} = 0.5 - \text{lah} \tag{35}$$

$$\begin{split}
\text{solarmidnight}
&= \text{sunrise} - \text{🝯ah} \\
&= \text{solarnoon} - \text{lah} - \text{🝯ah} \\
&= \text{sunset} - \text{law} - \text{🝯ah}
\end{split} \tag{36}$$

The range input below controls the yellow [law](#law) and the blue [🝯aw](#naw) in the diagram beneath it. At the Equator, the [law](#law) is always roughly half a day. During an equinox, the Sun rises a quarter turn from North and sets three quarter turns from North, so its sunrise and sunset azimuths happen to differ by the same half: 75% − 25% = 50%. On other days, sunrise and sunset shift toward North or South, but the [law](#law) at the Equator stays about half a day. If the [law](#law) is zero, a [polar night](https://en.wikipedia.org/wiki/Polar_night#:~:text=the%20Sun%20remains%20below%20the%20horizon%20for%20more%20than%2024%C2%A0hours) occurs. A day without a [🝯aw](#naw) is called a [polar day](https://en.wikipedia.org/wiki/Midnight_sun#:~:text=the%20Sun%20remains%20visible%20at%20the%20local%20midnight).

#### 17 Solar azimuth angle (saa)

The numbers in the diagram above are “[solar azimuth angle](https://en.wikipedia.org/wiki/Solar_azimuth_angle#:~:text=horizontal%20angle%20with%20respect%20to%20north)” ([saa](#saa)) militurns ([₥](#mt)). At solar noon, the [saa](#saa) is 0 [₥](#mt) if the latitude is less than the “solar [declination](https://en.wikipedia.org/wiki/Declination#:~:text=the%20angular%20distance%20from%20the%20celestial%20equator%20on%20the%20celestial%20sphere) angle” ([sda](#sda)), as it always is outside the [tropics](https://en.wikipedia.org/wiki/Tropics#:~:text=the%20regions%20of%20Earth%20surrounding%20the%20equator) in the [Southern Hemisphere](https://en.wikipedia.org/wiki/Southern_Hemisphere#:~:text=the%20half%20%28hemisphere%29%20of%20Earth%20that%20is%20south%20of%20the%20equator) and 500 [₥](#mt) if the latitude is greater than the [sda](#sda), as it always is outside the tropics in the [Northern Hemisphere](https://en.wikipedia.org/wiki/Northern_Hemisphere#:~:text=the%20half%20of%20Earth%20that%20is%20north%20of%20the%20equator). The [radio](https://observablehq.github.io/framework/inputs/radio#:~:text=allows%20the%20user%20to%20choose%20one%20of%20a%20given%20set%20of%20values)📻input above controls whether the midpoint of the [law](#law) is 0 or 500 [₥](#mt). To measure the [saa](#saa) during the [daytime](https://en.wikipedia.org/wiki/Daytime#:~:text=the%20period%20of%20the%20day%20in%20which%20the%20Sun%20is%20above%20the%20local%20horizon%20in%20a%20given%20location), point a compass🧭at the spot on the horizon below the Sun.

#### 18 Solar elevation angle (sea)

During an [equinox](https://en.wikipedia.org/wiki/Equinox#:~:text=a%20moment%20in%20time%20when%20the%20Sun%20appears%20directly%20above%20the%20equator) at the Equator, the Sun goes from East to West directly overhead, the [saa](#saa) flips like a switch from 0.25 [t](#t) to 0.75 [t](#t) at solar noon, the “[solar elevation angle](https://en.wikipedia.org/wiki/Solar_zenith_angle#Summary_of_special_angles:~:text=For%20example%2C%20the-,solar,-elevation%20angle%20is)” ([sea](#sea)) peaks at 0.25 [t](#t), and [ast](#ast) is 0.5 − sin([saa](#saa)) × (0.25 − [sea](#sea)). To obtain the [sea](#sea), we can use the height (h) of a vertical rod on a level surface and the length (L) of its shadow: [sea](#sea) = atan2(h, L).

#### 19 Inverse trigonometric functions

In addition to determining the [sea](#sea), the [atan2](https://en.wikipedia.org/wiki/Atan2#:~:text=function%20atan2%20is-,the%202%2Dargument%20arctangent,-.%20By%20definition%2C) function can also be used to calculate [ast](#ast), as shown in [Equation 37](#eq-astjing), where [j](#j) is a latitude measured in turns called [jīng](https://en.wikipedia.org/wiki/Meridian_arc#Full_meridian_(polar_perimeter):~:text=The%20polar%20Earth%27s%20circumference%20is%20simply%20four%20times%20quarter%20meridian) ([j](#j)). In Dec, [inverse trigonometric](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions#:~:text=obtain%20an%20angle%20from%20any%20of%20the%20angle%27s%20trigonometric%20ratios) functions like [atan2](https://en.wikipedia.org/wiki/Atan2#:~:text=function%20atan2%20is-,the%202%2Dargument%20arctangent,-.%20By%20definition%2C) yield [t](#t) as opposed to [rad](#rad). At the Equator ([j](#j) = 0), the latitude is zero and [Equation 37](#eq-astjing) simplifies to [ast](#ast) = 0.5 + atan2(-sin([saa](#saa))cos([sea](#sea)), sin([sea](#sea))).

$$\text{ast} = 0.5 + \text{atan2}\!\!\left(
\begin{aligned}
& \text{-sin(saa)cos(sea),} \\
& \text{sin(sea)cos(j) } - \\
& \text{cos(saa)cos(sea)sin(j)}
\end{aligned}
\right)
\tag{37}$$

$$\text{ast} =
\begin{cases}
\text{saa} & \text{j} = 0.25 \\
0.5 + \text{atan2(-sin(saa)cos(sea), sin(sea))} & \text{j} = 0 \\
(1.5 - \text{saa}) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 & \text{j} = -0.25
\end{cases}
\tag{38}$$

At the North Pole ([j](#j) = 0.25), the latitude is 0.25 [j](#j) and [Equation 37](#eq-astjing) simplifies to [ast](#ast) = [saa](#saa). At the South Pole ([j](#j) = -0.25), the latitude is -0.25 [j](#j) and [Equation 37](#eq-astjing) simplifies to [ast](#ast) = 0.5 − [saa](#saa) before solar noon or [ast](#ast) = 1.5 − [saa](#saa) after solar noon. In between the Equator and the South or North Pole (-0.25 \< [j](#j) \< 0 ∨ 0 \< [j](#j) \< 0.25), we should use Equation [21](#eq-ast), [37](#eq-astjing), or [39](#eq-astsha).

Unlike [Equation 37](#eq-astjing), [Equation 39](#eq-astsha) requires a [sda](#sda). Whereas latitude is the angle from the Equator in the [geographic coordinate system](https://en.wikipedia.org/wiki/Geographic_coordinate_system#:~:text=a%20spherical%20or%20geodetic%20coordinate%20system%20for%20measuring%20and%20communicating%20positions%20directly%20on%20Earth%20as%20latitude%20and%20longitude), declination is the angle from the [celestial equator](https://en.wikipedia.org/wiki/Celestial_equator) in the [equatorial coordinate system](https://en.wikipedia.org/wiki/Equatorial_coordinate_system#:~:text=a%20celestial%20coordinate%20system%20widely%20used%20to%20specify%20the%20positions%20of%20celestial%20objects). For simplicity, we can use the harmonic model in [Equation 24](#eq-eot), with a separate set of fitted coefficients, for both the [eot](#eot) and [sda](#sda). The line plot below shows [sda](#sda) over the course of a year.

$$\text{ast} = 0.5 + \text{arccos}\!\!\left(\dfrac{\text{sin(sea)} - \text{sin(j)sin(sda)}}{\text{cos(j)cos(sda)}}\right) \times
\begin{cases}
\text{-}1 & 0 \le \text{saa} < 0.5 \\
1 & 0.5 \le \text{saa} < 1
\end{cases}
\tag{39}$$

$$\begin{split}
\text{sda} & = \text{a}_0 \\
& + \text{a}_1 \times \text{cos(toy)} \\
& + \text{a}_2 \times \text{sin(toy)} \\
& + \text{a}_3 \times \text{cos(2} \times \text{toy)} \\
& + \text{a}_4 \times \text{sin(2} \times \text{toy)}
\end{split} \tag{40}$$

#### 20 Equinoxes and solstices

In the line plot above, [zero crossings](https://en.wikipedia.org/wiki/Zero_crossing#:~:text=a%20point%20where%20the%20sign%20of%20a%20mathematical%20function%20changes) are [equinoxes](https://en.wikipedia.org/wiki/Equinox#:~:text=a%20moment%20in%20time%20when%20the%20Sun%20appears%20directly%20above%20the%20equator%2C%20rather%20than%20to%20its%20north%20or%20south) and [stationary points](https://en.wikipedia.org/wiki/Stationary_point#:~:text=a%20point%20on%20the%20graph%20of%20the%20function%20where%20the%20function%27s%20derivative%20is%20zero) are [solstices](https://en.wikipedia.org/wiki/Solstice#:~:text=the%20time%20when%20the%20Sun%20reaches%20its%20most%20northerly%20or%20southerly%20sun%20path%20relative%20to%20the%20celestial%20equator%20on%20the%20celestial%20sphere). From the northward to the southward equinox, the [sda](#sda) is positive and every [law](#law) in the Northern Hemisphere is longer than the [law](#law) at the Equator, which is longer than every [law](#law) in the Southern Hemisphere. The opposite is true from the southward to the northward equinox.

##### Latitudinal hemisphere populations

The chart below splits the [Socioeconomic Data and Applications Center](https://www.earthdata.nasa.gov/centers/sedac-daac) population data into two bars representing the Northern and Southern Hemispheres and then further divides each bar by [UTC](#utc) offset. Nearly 7 billion out of a total of almost 8 billion people live in the Northern Hemisphere and therefore experience the longest [law](#law) of the year at the [northern solstice](https://en.wikipedia.org/wiki/June_solstice#:~:text=In%20the%20Northern%20Hemisphere%2C%20the%20June%20solstice%20is%20the%20summer%20solstice%20%28the%20day%20with%20the%20longest%20period%20of%20daylight%29%2C%20while%20in%20the%20Southern%20Hemisphere%20it%20is%20the%20winter%20solstice%20%28the%20day%20with%20the%20shortest%20period%20of%20daylight%29).

The top range input below picks the [🝰oy](#doy) that we will turn into a [toy](#toy) and then pass to our [sda](#sda) model. The two range inputs beneath the [🝰oy](#doy) input choose the geographic coordinates needed to find the sunrise and sunset [to🝰](#tod). While the sunrise and sunset [to🝰](#tod) rely on all three range inputs, the [law](#law) depends on the [🝰oy](#doy) and latitude but not on longitude: − = .

$$\text{sunset} - \text{sunrise} = \text{law} \tag{41}$$

$$\text{lah} = \text{arccos}(\max(\text{-}1, \min(1, \text{x}))) \tag{42}$$

$$\text{x} = \dfrac{\text{sin(-0.002314)} - \text{sin(j)sin(sda)}}{\text{cos(j)cos(sda)}} \tag{43}$$

[Equation 42](#eq-lah) computes the [lah](#lah) from the latitude ([j](#j)) and the [sda](#sda). At sunrise and sunset, the center of the Sun is about 0.002314 [t](#t) (0.833 degrees) below the horizon, because the atmosphere bends sunlight and the top edge of the Sun appears before its center, so [Equation 42](#eq-lah) puts a [sea](#sea) of -0.002314 [t](#t) into the arccos part of [Equation 39](#eq-astsha). Limiting the fraction to the range from -1 to 1 makes the [lah](#lah) 0 during a polar night and 0.5 during a polar day.

In the equation above, the sunset [to🝰](#tod) is the [minuend](https://en.wiktionary.org/wiki/minuend#:~:text=A%20number%20or%20quantity%20from%20which%20another%20is%20to%20be%20subtracted), the sunrise [to🝰](#tod) is the [subtrahend](https://en.wikipedia.org/wiki/Subtraction#:~:text=number%20being%20subtracted), and the [law](#law) is the [difference](https://en.wikipedia.org/wiki/Subtraction#Notation_and_terminology:~:text=The%20result%20is%20the%20difference): sunset − sunrise = [law](#law). If we replace the sunset [to🝰](#tod) with the current [to🝰](#tod) and the sunrise [to🝰](#tod) with the sunset [to🝰](#tod), the difference will no longer be the [law](#law) but rather the time until sunset if it is negative or since sunset if it is positive: = .

#### 21 Current elapsed remaining

In general, the subtrahend is the time of an event such as a rocket🚀launch and the difference is the negative [remaining time](https://en.wikipedia.org/wiki/Countdown#:~:text=the%20time%20remaining%20before%20an%20event) if the minuend is less than the subtrahend or the positive [elapsed time](https://en.wikipedia.org/wiki/Mission_Elapsed_Time) if the minuend is greater than the subtrahend. When the minuend is the current time, the difference acts as a “[T minus (T−) countdown](https://en.wikipedia.org/wiki/Countdown#:~:text=a%20sequence%20of%20backward%20counting%20to%20indicate%20the%20time%20remaining)” or “[T plus (T+) countup](https://en.wikipedia.org/wiki/Countdown#:~:text=After%20a%20launch%2C%20most%20countdown%20clocks%20begin%20to%20show%20Mission%20Elapsed%20Time)”.

$$\begin{cases}\text{difference}<0&{\text{if } \text{minuend} < \text{subtrahend};}\\\text{difference}=0&{\text{if minuend} = \text{subtrahend};}\\\text{difference}>0&{\text{if minuend}>\text{subtrahend.}}\end{cases} \tag{44}$$

#### 22 Webpage load time

The difference between a minuend and subtrahend is intended to be a duration, whereas the minuend and subtrahend themselves are supposed to be [to🝰](#tod) that represent [time points](https://en.wikipedia.org/wiki/Time_point#:~:text=an%20instant%2C%20analogous%20to%20a%20geometrical%20point%20in%20space). If the minuend is the current [to🝰](#tod) and the subtrahend is the [to🝰](#tod) when this webpage loaded, the difference will be the duration since this webpage loaded: =  + .

#### 23 Positive interval to🝰 (pit)

A [to🝰](#tod) can be either a “positive interval [to🝰](#tod)” ([pit](#pit)) that counts up the time since the “beginning of day” ([bod](#bod)) or a “negative interval [to🝰](#tod)” ([nit](#nit)) that counts down the time until the “end of day” ([eod](#eod)). The difference between a [pit](#pit) and an [eod](#eod) is a [nit](#nit): [pit](#pit) − [eod](#eod) = [nit](#nit). The [eod](#eod) is equal to one day or 10⁵ [b](#b). In [b](#b), the current Zone 0 [nit](#nit) is − 10⁵ = .

#### 24 Positive integer 🝰oy (pi🝰)

Similarly, a [🝰oy](#doy) can be either a “positive integer [🝰oy](#doy)” ([pi🝰](#pid)) that counts up the days since the “beginning of year” ([boy](#boy)) or a “negative integer [🝰oy](#doy)” ([ni🝰](#nid)) that counts down the days until the “end of year” ([eoy](#eoy)) and an [ada](#ada) can be either a “positive interval [ada](#ada)” ([pia](#pia)) that joins a [pi🝰](#pid) and [pit](#pit) or a “negative interval [ada](#ada)” ([nia](#nia)) that links an [ni🝰](#nid) and [nit](#nit): [nia](#nia) = [ni🝰](#nid) + [nit](#nit) = [pia](#pia) − [eoy](#eoy).

When a [🝰oy](#doy) and a [to🝰](#tod) are in the same equation, we multiply the [to🝰](#tod) by a conversion factor or divide it by an inverse conversion factor so that its measurement unit matches that of the [🝰oy](#doy): =  + / 10⁵ =  + / 10⁵. If the subtrahend is an [eod](#eod), it disappears after advancing the [🝰oy](#doy) by one day and turning the [to🝰](#tod) from a [pit](#pit) into a [nit](#nit).

#### 25 Year of era (yoe)

Likewise, a subtrahend that is an [eoy](#eoy) is not displayed as part of a [🝰oy](#doy) or an [ada](#ada) because it becomes incorporated into the “year of era” ([yoe](#yoe)):  + / =  + / . Essentially, the [🝰oy](#doy) takes up any amount of time that spills over from the [to🝰](#tod) and the [yoe](#yoe) absorbs any amount of time that does not fit into the [🝰oy](#doy).

The [ada](#ada) is like a [sōzu](https://en.wikipedia.org/wiki/Shishi-odoshi#:~:text=a%20type%20of%20water%20fountain%20used%20in%20Japanese%20gardens), a Japanese garden fountain that fills until it reaches a tipping point, empties out, and then begins to fill up again. In this analogy, time flows like water from the [ada](#ada) to the [yoe](#yoe), the [eoy](#eoy) is the total volume of the sōzu, the [pia](#pia) is the volume that is filled with water, and the absolute value of the [nia](#nia) is the volume that is empty: [eoy](#eoy) = [pia](#pia) − [nia](#nia).

[![A bamboo sōzu at Higashiyama Botanical Garden slowly fills with water, tips forward to empty it, and swings back up to fill again](../../asset/Higashiyama_Botanical_Garden_Shishiodoshi_20170617.gif)](../../asset/Higashiyama_Botanical_Garden_Shishiodoshi_20170617.gif) [Wikimedia](https://commons.wikimedia.org/wiki/File:Higashiyama_Botanical_Garden_Shishiodoshi_20170617.gif)

#### 26 Time of miliday (tom)

Just as we can divide an [ada](#ada) into a [🝰oy](#doy) and [to🝰](#tod), we can split a [to🝰](#tod) into a “miliday of day” ([mod](#mod)) and a “time of miliday” ([tom](#tom)): [to🝰](#tod) = [mod](#mod) × 100 + [tom](#tom). Multiplying a [mod](#mod) by 100 converts it from [m🝰](#md) to [b](#b). To distinguish the [tom](#tom) from the [mod](#mod), we can express the first digit of the [tom](#tom) in [b9](#b9) rather than [b10](#b10): = × 100 + ≈ = × 100 + .

#### 27 Simulated watch face

The range input below sets the [tzo](#tzo) for the watch [face](https://en.wikipedia.org/wiki/Clock_face#:~:text=displays%20time%20through%20the%20use%20of%20a%20flat%20dial%20with%20reference%20marks) simulation beneath it. The radio inputs in between the range input and simulation determine whether the simulated watch face is circular or rectangular and whether it has 90 [s](#s) or 100 [b](#b) [marks](https://en.wikipedia.org/wiki/Hatch_mark#Unit_and_value_marks:~:text=The%20distance%20between%20adjacent%20marks%20is%20one%20unit). An [m🝰](#md) divides evenly into thirds, sixths, or ninths with [s](#s), quarters with [b](#b), and halves, fifths, or tenths with either unit.

The “Ticks” radio input above refers to the tick marks on the simulated watch face above and how many times the simulated watch ticks per [m🝰](#md) ([Mq](#Mq)). I used the [`librosa`](https://librosa.org) [Python](https://www.python.org) [library](https://en.wikipedia.org/wiki/Library_%28computing%29#:~:text=a%20collection%20of%20resources%20that%20can%20be%20used%20during%20software%20development) to determine that the [tempo](https://en.wikipedia.org/wiki/Tempo#:~:text=pace%20of%20a%20given%20composition) of the 1988 song “[Don’t Worry, Be Happy](https://en.wikipedia.org/wiki/Don%27t_Worry,_Be_Happy#:~:text=a%201988%20song%20by%20Bobby%20McFerrin)” is ~100.566 [Mq](#Mq) or ~1.00566 per [b](#b) ([Lq](#Lq)). Whereas [Mq](#Mq) and [Lq](#Lq) measure [rates](https://en.wikipedia.org/wiki/Rate_%28mathematics%29#:~:text=the%20denominator%20is%20a%20time%20duration), [m🝰](#md) and [b](#b) measure [durations](https://en.wikipedia.org/wiki/Duration#:~:text=amount%20of%20time%20elapsed%20between%20two%20events).

#### 28 French decimal time

Dec is not the first system to use [decimal time](https://en.wikipedia.org/wiki/Decimal_time#France). During the [French Revolution](https://en.wikipedia.org/wiki/French_Revolution), decimal time was mandatory for French public records for 197 days ([🝰](#d)), from 1794+205 to 1795+037. On 1998+236, the Swatch corporation announced [Swatch Internet Time](https://en.wikipedia.org/wiki/Swatch_Internet_Time), which divides the day into 1000 “.beats” (a Swatch .beat is 1 [m🝰](#md), whereas a beat is 1 [l🝰](#ld)), only has one time zone, and is displayed by Dec as [mod](#mod)−β.

#### Next

The next article in the [Dec section](../../dec) of my [site](../..) shows how we can combine [Dec dates](../../dec/date) and times into [Dec snaps](../../dec/snap)🫰, which are analogous to the [combined date and time representations](https://en.wikipedia.org/wiki/ISO_8601#Combined_date_and_time_representations) in the [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#:~:text=an%20international%20standard%20covering%20the%20worldwide%20exchange%20and%20communication%20of%20date%20and%20time%2Drelated%20data) international standard for dates and times. The final article in the Dec section demonstrates how Dec dates, times, and snaps🫰can be paired up to express [time intervals](https://en.wikipedia.org/wiki/ISO_8601#Time_intervals:~:text=the%20intervening%20time%20between%20two%20time%20points) called Dec [spans](../../dec/span)🌈.

![](data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iODI5LjY4NzUiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyIgeGxpbms9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGxpbmsiIGNsYXNzPSJmbG93Y2hhcnQgZGVjbmF2LXN2ZyIgdmlld2JveD0iMCAwIDgyOS42ODc1IDk0IiByb2xlPSJncmFwaGljcy1kb2N1bWVudCBkb2N1bWVudCIgYXJpYS1yb2xlZGVzY3JpcHRpb249ImZsb3djaGFydC12MiIgaGVpZ2h0PSI5NCI+CjxnPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRFbmQiIGNsYXNzPSJtYXJrZXIgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTAgMTAiIHJlZng9IjUiIHJlZnk9IjUiIG1hcmtlcnVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgbWFya2Vyd2lkdGg9IjgiIG1hcmtlcmhlaWdodD0iOCIgb3JpZW50PSJhdXRvIj48cGF0aCBkPSJNIDAgMCBMIDEwIDUgTCAwIDEwIHoiIGNsYXNzPSJhcnJvd01hcmtlclBhdGgiIHN0eWxlPSJzdHJva2Utd2lkdGg6IDE7IHN0cm9rZS1kYXNoYXJyYXk6IDEsIDA7IiAvPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRTdGFydCIgY2xhc3M9Im1hcmtlciBmbG93Y2hhcnQtdjIiIHZpZXdib3g9IjAgMCAxMCAxMCIgcmVmeD0iNC41IiByZWZ5PSI1IiBtYXJrZXJ1bml0cz0idXNlclNwYWNlT25Vc2UiIG1hcmtlcndpZHRoPSI4IiBtYXJrZXJoZWlnaHQ9IjgiIG9yaWVudD0iYXV0byI+PHBhdGggZD0iTSAwIDUgTCAxMCAxMCBMIDEwIDAgeiIgY2xhc3M9ImFycm93TWFya2VyUGF0aCIgc3R5bGU9InN0cm9rZS13aWR0aDogMTsgc3Ryb2tlLWRhc2hhcnJheTogMSwgMDsiIC8+PC9tYXJrZXI+PG1hcmtlciBpZD0ibWVybWFpZC0xNzg5Nzk1ODg3NTk3X2Zsb3djaGFydC12Mi1jaXJjbGVFbmQiIGNsYXNzPSJtYXJrZXIgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTAgMTAiIHJlZng9IjExIiByZWZ5PSI1IiBtYXJrZXJ1bml0cz0idXNlclNwYWNlT25Vc2UiIG1hcmtlcndpZHRoPSIxMSIgbWFya2VyaGVpZ2h0PSIxMSIgb3JpZW50PSJhdXRvIj48Y2lyY2xlIGN4PSI1IiBjeT0iNSIgcj0iNSIgY2xhc3M9ImFycm93TWFya2VyUGF0aCIgc3R5bGU9InN0cm9rZS13aWR0aDogMTsgc3Ryb2tlLWRhc2hhcnJheTogMSwgMDsiPjwvY2lyY2xlPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItY2lyY2xlU3RhcnQiIGNsYXNzPSJtYXJrZXIgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTAgMTAiIHJlZng9Ii0xIiByZWZ5PSI1IiBtYXJrZXJ1bml0cz0idXNlclNwYWNlT25Vc2UiIG1hcmtlcndpZHRoPSIxMSIgbWFya2VyaGVpZ2h0PSIxMSIgb3JpZW50PSJhdXRvIj48Y2lyY2xlIGN4PSI1IiBjeT0iNSIgcj0iNSIgY2xhc3M9ImFycm93TWFya2VyUGF0aCIgc3R5bGU9InN0cm9rZS13aWR0aDogMTsgc3Ryb2tlLWRhc2hhcnJheTogMSwgMDsiPjwvY2lyY2xlPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItY3Jvc3NFbmQiIGNsYXNzPSJtYXJrZXIgY3Jvc3MgZmxvd2NoYXJ0LXYyIiB2aWV3Ym94PSIwIDAgMTEgMTEiIHJlZng9IjEyIiByZWZ5PSI1LjIiIG1hcmtlcnVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgbWFya2Vyd2lkdGg9IjExIiBtYXJrZXJoZWlnaHQ9IjExIiBvcmllbnQ9ImF1dG8iPjxwYXRoIGQ9Ik0gMSwxIGwgOSw5IE0gMTAsMSBsIC05LDkiIGNsYXNzPSJhcnJvd01hcmtlclBhdGgiIHN0eWxlPSJzdHJva2Utd2lkdGg6IDI7IHN0cm9rZS1kYXNoYXJyYXk6IDEsIDA7IiAvPjwvbWFya2VyPjxtYXJrZXIgaWQ9Im1lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItY3Jvc3NTdGFydCIgY2xhc3M9Im1hcmtlciBjcm9zcyBmbG93Y2hhcnQtdjIiIHZpZXdib3g9IjAgMCAxMSAxMSIgcmVmeD0iLTEiIHJlZnk9IjUuMiIgbWFya2VydW5pdHM9InVzZXJTcGFjZU9uVXNlIiBtYXJrZXJ3aWR0aD0iMTEiIG1hcmtlcmhlaWdodD0iMTEiIG9yaWVudD0iYXV0byI+PHBhdGggZD0iTSAxLDEgbCA5LDkgTSAxMCwxIGwgLTksOSIgY2xhc3M9ImFycm93TWFya2VyUGF0aCIgc3R5bGU9InN0cm9rZS13aWR0aDogMjsgc3Ryb2tlLWRhc2hhcnJheTogMSwgMDsiIC8+PC9tYXJrZXI+PGcgY2xhc3M9InJvb3QiPjxnIGNsYXNzPSJjbHVzdGVycyI+PC9nPjxnIGNsYXNzPSJlZGdlUGF0aHMiPjxwYXRoIGQ9Ik0xMjAuOTIyLDQ3TDEyNS4wODksNDdDMTI5LjI1NSw0NywxMzcuNTg5LDQ3LDE0NS4yNTUsNDdDMTUyLjkyMiw0NywxNTkuOTIyLDQ3LDE2My40MjIsNDdMMTY2LjkyMiw0NyIgaWQ9IkxfQV9CXzAiIGNsYXNzPSJlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGVkZ2UtdGhpY2tuZXNzLW5vcm1hbCBlZGdlLXBhdHRlcm4tc29saWQgZmxvd2NoYXJ0LWxpbmsiIHN0eWxlPSI7IiBkYXRhLWVkZ2U9InRydWUiIGRhdGEtZXQ9ImVkZ2UiIGRhdGEtaWQ9IkxfQV9CXzAiIGRhdGEtcG9pbnRzPSJXM3NpZUNJNk1USXdMamt5TVRnM05Td2llU0k2TkRkOUxIc2llQ0k2TVRRMUxqa3lNVGczTlN3aWVTSTZORGQ5TEhzaWVDSTZNVGN3TGpreU1UZzNOU3dpZVNJNk5EZDlYUT09IiBtYXJrZXItZW5kPSJ1cmwoI21lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRFbmQpIiAvPjxwYXRoIGQ9Ik0yOTUuNzAzLDQ3TDI5OS44Nyw0N0MzMDQuMDM2LDQ3LDMxMi4zNyw0NywzMjAuMDM2LDQ3QzMyNy43MDMsNDcsMzM0LjcwMyw0NywzMzguMjAzLDQ3TDM0MS43MDMsNDciIGlkPSJMX0JfQ18wIiBjbGFzcz0iZWRnZS10aGlja25lc3Mtbm9ybWFsIGVkZ2UtcGF0dGVybi1zb2xpZCBlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGZsb3djaGFydC1saW5rIiBzdHlsZT0iOyIgZGF0YS1lZGdlPSJ0cnVlIiBkYXRhLWV0PSJlZGdlIiBkYXRhLWlkPSJMX0JfQ18wIiBkYXRhLXBvaW50cz0iVzNzaWVDSTZNamsxTGpjd016RXlOU3dpZVNJNk5EZDlMSHNpZUNJNk16SXdMamN3TXpFeU5Td2llU0k2TkRkOUxIc2llQ0k2TXpRMUxqY3dNekV5TlN3aWVTSTZORGQ5WFE9PSIgbWFya2VyLWVuZD0idXJsKCNtZXJtYWlkLTE3ODk3OTU4ODc1OTdfZmxvd2NoYXJ0LXYyLXBvaW50RW5kKSIgLz48cGF0aCBkPSJNNDcxLjUzMSw0N0w0NzUuNjk4LDQ3QzQ3OS44NjUsNDcsNDg4LjE5OCw0Nyw0OTUuODY1LDQ3QzUwMy41MzEsNDcsNTEwLjUzMSw0Nyw1MTQuMDMxLDQ3TDUxNy41MzEsNDciIGlkPSJMX0NfRF8wIiBjbGFzcz0iZWRnZS10aGlja25lc3Mtbm9ybWFsIGVkZ2UtcGF0dGVybi1zb2xpZCBlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGZsb3djaGFydC1saW5rIiBzdHlsZT0iOyIgZGF0YS1lZGdlPSJ0cnVlIiBkYXRhLWV0PSJlZGdlIiBkYXRhLWlkPSJMX0NfRF8wIiBkYXRhLXBvaW50cz0iVzNzaWVDSTZORGN4TGpVek1USTFMQ0o1SWpvME4zMHNleUo0SWpvME9UWXVOVE14TWpVc0lua2lPalEzZlN4N0luZ2lPalV5TVM0MU16RXlOU3dpZVNJNk5EZDlYUT09IiBtYXJrZXItZW5kPSJ1cmwoI21lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRFbmQpIiAvPjxwYXRoIGQ9Ik02NDYuNjA5LDQ3TDY1MC43NzYsNDdDNjU0Ljk0Myw0Nyw2NjMuMjc2LDQ3LDY3MC45NDMsNDdDNjc4LjYwOSw0Nyw2ODUuNjA5LDQ3LDY4OS4xMDksNDdMNjkyLjYwOSw0NyIgaWQ9IkxfRF9FXzAiIGNsYXNzPSJlZGdlLXRoaWNrbmVzcy1ub3JtYWwgZWRnZS1wYXR0ZXJuLXNvbGlkIGVkZ2UtdGhpY2tuZXNzLW5vcm1hbCBlZGdlLXBhdHRlcm4tc29saWQgZmxvd2NoYXJ0LWxpbmsiIHN0eWxlPSI7IiBkYXRhLWVkZ2U9InRydWUiIGRhdGEtZXQ9ImVkZ2UiIGRhdGEtaWQ9IkxfRF9FXzAiIGRhdGEtcG9pbnRzPSJXM3NpZUNJNk5qUTJMall3T1RNM05Td2llU0k2TkRkOUxIc2llQ0k2TmpjeExqWXdPVE0zTlN3aWVTSTZORGQ5TEhzaWVDSTZOamsyTGpZd09UTTNOU3dpZVNJNk5EZDlYUT09IiBtYXJrZXItZW5kPSJ1cmwoI21lcm1haWQtMTc4OTc5NTg4NzU5N19mbG93Y2hhcnQtdjItcG9pbnRFbmQpIiAvPjwvZz48ZyBjbGFzcz0iZWRnZUxhYmVscyI+PGcgY2xhc3M9ImVkZ2VMYWJlbCI+PGcgY2xhc3M9ImxhYmVsIiBkYXRhLWlkPSJMX0FfQl8wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgwLCAwKSI+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjAiIGhlaWdodD0iMCI+PGRpdiBjbGFzcz0ibGFiZWxCa2ciIGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHA+PHNwYW4gY2xhc3M9ImVkZ2VMYWJlbCI+PC9zcGFuPjwvcD4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjxnIGNsYXNzPSJlZGdlTGFiZWwiPjxnIGNsYXNzPSJsYWJlbCIgZGF0YS1pZD0iTF9CX0NfMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMCwgMCkiPjxmb3JlaWdub2JqZWN0IHdpZHRoPSIwIiBoZWlnaHQ9IjAiPjxkaXYgY2xhc3M9ImxhYmVsQmtnIiBkYXRhLXhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5L3hodG1sIiBzdHlsZT0iZGlzcGxheTogdGFibGUtY2VsbDsgd2hpdGUtc3BhY2U6IG5vd3JhcDsgbGluZS1oZWlnaHQ6IDEuNTsgbWF4LXdpZHRoOiAyMDBweDsgdGV4dC1hbGlnbjogY2VudGVyOyI+CjxwPjxzcGFuIGNsYXNzPSJlZGdlTGFiZWwiPjwvc3Bhbj48L3A+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48ZyBjbGFzcz0iZWRnZUxhYmVsIj48ZyBjbGFzcz0ibGFiZWwiIGRhdGEtaWQ9IkxfQ19EXzAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDAsIDApIj48Zm9yZWlnbm9iamVjdCB3aWR0aD0iMCIgaGVpZ2h0PSIwIj48ZGl2IGNsYXNzPSJsYWJlbEJrZyIgZGF0YS14bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IHRhYmxlLWNlbGw7IHdoaXRlLXNwYWNlOiBub3dyYXA7IGxpbmUtaGVpZ2h0OiAxLjU7IG1heC13aWR0aDogMjAwcHg7IHRleHQtYWxpZ246IGNlbnRlcjsiPgo8cD48c3BhbiBjbGFzcz0iZWRnZUxhYmVsIj48L3NwYW4+PC9wPgo8L2Rpdj4KPC9mb3JlaWdub2JqZWN0PjwvZz48L2c+PGcgY2xhc3M9ImVkZ2VMYWJlbCI+PGcgY2xhc3M9ImxhYmVsIiBkYXRhLWlkPSJMX0RfRV8wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgwLCAwKSI+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjAiIGhlaWdodD0iMCI+PGRpdiBjbGFzcz0ibGFiZWxCa2ciIGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHA+PHNwYW4gY2xhc3M9ImVkZ2VMYWJlbCI+PC9zcGFuPjwvcD4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvZz48ZyBjbGFzcz0ibm9kZXMiPjxhIGhyZWY9Ii4uLy4uL2RlYyIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUEtMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNjQuNDYwOTM3NSwgNDcpIj48cmVjdCBjbGFzcz0iYmFzaWMgbGFiZWwtY29udGFpbmVyIiBzdHlsZSB4PSItNTYuNDYwOTM3NSIgeT0iLTM5IiB3aWR0aD0iMTEyLjkyMTg3NSIgaGVpZ2h0PSI3OCIgLz48ZyBjbGFzcz0ibGFiZWwiIHN0eWxlIHRyYW5zZm9ybT0idHJhbnNsYXRlKC0yNi40NjA5Mzc1LCAtMjQpIj48cmVjdCAvPjxmb3JlaWdub2JqZWN0IHdpZHRoPSI1Mi45MjE4NzUiIGhlaWdodD0iNDgiPjxkaXYgZGF0YS14bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IHRhYmxlLWNlbGw7IHdoaXRlLXNwYWNlOiBub3dyYXA7IGxpbmUtaGVpZ2h0OiAxLjU7IG1heC13aWR0aDogMjAwcHg7IHRleHQtYWxpZ246IGNlbnRlcjsiPgo8c3BhbiBjbGFzcz0ibm9kZUxhYmVsIj4KPHA+CkRlYwo8L3A+CjxwPjwvcD48L3NwYW4+CjwvZGl2Pgo8L2ZvcmVpZ25vYmplY3Q+PC9nPjwvZz48L2E+PGEgaHJlZj0iLi4vLi4vZGVjL2RhdGUiIGNsYXNzPSJkZWNuYXYtbGluayBuby1leHRlcm5hbCI+PGcgY2xhc3M9Im5vZGUgZGVmYXVsdCIgaWQ9ImZsb3djaGFydC1CLTEiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzMy4zMTI1LCA0NykiPjxyZWN0IGNsYXNzPSJiYXNpYyBsYWJlbC1jb250YWluZXIiIHN0eWxlIHg9Ii02Mi4zOTA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNC43ODEyNSIgaGVpZ2h0PSI3OCIgLz48ZyBjbGFzcz0ibGFiZWwiIHN0eWxlIHRyYW5zZm9ybT0idHJhbnNsYXRlKC0zMi4zOTA2MjUsIC0yNCkiPjxyZWN0IC8+PGZvcmVpZ25vYmplY3Qgd2lkdGg9IjY0Ljc4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgpkYXRlCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48YSBocmVmPSIuLi8uLi9kZWMvdGltZSIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUMtMiIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNDA4LjYxNzE4NzUsIDQ3KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTYyLjkxNDA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNS44MjgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuOTE0MDYyNSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNjUuODI4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgp0aW1lCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48YSBocmVmPSIuLi8uLi9kZWMvc25hcCIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUQtMyIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNTg0LjA3MDMxMjUsIDQ3KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTYyLjUzOTA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNS4wNzgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuNTM5MDYyNSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNjUuMDc4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgpzbmFwCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48YSBocmVmPSIuLi8uLi9kZWMvc3BhbiIgY2xhc3M9ImRlY25hdi1saW5rIG5vLWV4dGVybmFsIj48ZyBjbGFzcz0ibm9kZSBkZWZhdWx0IiBpZD0iZmxvd2NoYXJ0LUUtNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoNzU5LjE0ODQzNzUsIDQ3KSI+PHJlY3QgY2xhc3M9ImJhc2ljIGxhYmVsLWNvbnRhaW5lciIgc3R5bGUgeD0iLTYyLjUzOTA2MjUiIHk9Ii0zOSIgd2lkdGg9IjEyNS4wNzgxMjUiIGhlaWdodD0iNzgiIC8+PGcgY2xhc3M9ImxhYmVsIiBzdHlsZSB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMzIuNTM5MDYyNSwgLTI0KSI+PHJlY3QgLz48Zm9yZWlnbm9iamVjdCB3aWR0aD0iNjUuMDc4MTI1IiBoZWlnaHQ9IjQ4Ij48ZGl2IGRhdGEteG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiB0YWJsZS1jZWxsOyB3aGl0ZS1zcGFjZTogbm93cmFwOyBsaW5lLWhlaWdodDogMS41OyBtYXgtd2lkdGg6IDIwMHB4OyB0ZXh0LWFsaWduOiBjZW50ZXI7Ij4KPHNwYW4gY2xhc3M9Im5vZGVMYWJlbCI+CjxwPgpzcGFuCjwvcD4KPHA+PC9wPjwvc3Bhbj4KPC9kaXY+CjwvZm9yZWlnbm9iamVjdD48L2c+PC9nPjwvYT48L2c+PC9nPjwvZz48L3N2Zz4=)

Please spread the good word about Dec using the citation information at the bottom of this article. You may also want to cite the Observable notebooks that I adapted into the clock🕓, bar📊chart, map🗺️, and daylight☀️plot visualizations in this article or the 2014 blog post which proposed a system of 20 decimal time zones, each 5 [c🝰](#cd) wide, based on the [Greenwich Meridian](https://en.wikipedia.org/wiki/Prime_meridian_(Greenwich)#:~:text=a%20geographical%20reference%20line%20that%20passes%20through%20the%20Royal%20Observatory%2C%20Greenwich%2C%20in%20London%2C%20England):

- [Pearson, Tom](https://www.2x2.graphics). *2013**+124*. “Simple D3 clock.” +. <https://observablehq.com/@d3/simple-clock>.
- [Heyen, Frank](https://fheyen.github.io). *2021**+246*. “BarChart Clock.” +. <https://observablehq.com/@fheyen/barchart-clock>.
- [Johnson, Ian](https://enjalot.github.io). *2021**+090*. “Draggable World Map Coordinates Input.” +. <https://observablehq.com/@enjalot/draggable-world-map-coordinates-input>.
- [Bridges, Dan](https://www.danbridges.org). *2021**+311*. “Visualizing Seasonal Daylight.” +. <https://observablehq.com/@dbridges/visualizing-seasonal-daylight>.
- [Clements, John](https://www.brinckerhoff.org). *2014**+091*, “Decimal Time Zones.” +. <https://www.brinckerhoff.org/blog/2014/05/31/decimal-time-zones>.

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
- id: laptev2026time
  author:
    - family: Laptev
      given: Martin
  title: Declock
  url: https://maptv.github.io/dec/time
  issued:
    literal: 2026+285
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
@misc{laptev2026time,
  author = "Martin Laptev",
  title = "Declock",
  url = "https://maptv.github.io/dec/time",
  year = 2026+285
}
```

In addition to storing metadata in a bibliography file, we can keep instructions regarding how to style citations and references in a [Citation Style Language](https://quarto.org/docs/authoring/citations#sec-citations-style) (csl) file. If we do not provide a csl file, Quarto will follow the [Chicago Manual of Style](https://chicagomanualofstyle.org) when processing parenthetical citations: ([Hinnant 2021+185](#ref-hinnant2021date)), narrative citations: ([2021+185](#ref-hinnant2021date)), and references:

[Hinnant, Howard](https://howardhinnant.github.io). 2021+185. *`chrono`-Compatible Low-Level Date Algorithms*. <https://howardhinnant.github.io/date_algorithms.html>.

When provided with [`nature.csl`](https://github.com/citation-style-language/styles/blob/master/nature.csl), [`american-medical-association.csl`](https://github.com/citation-style-language/styles/blob/master/american-medical-association.csl), or a similar csl file, Quarto will produce superscript numeric citations, which look just like Quarto [footnotes](https://quarto.org/docs/authoring/markdown-basics#footnotes): [^1]. Unlike Quarto citations, Quarto footnotes do not require any additional files or configuration. A Quarto output file can have both a [Footnotes](#footnotes) and [References](#refs) section.

#### Glossary

- [au](#astronomicalunit): astronomical unit, the average distance between the Sun and the Earth, 3.74 Mo, 149597870700 SI meters
- [b](#beat): beat, a liliday (l🝰), 10⁻⁵ day, 864 SI milliseconds, 10⁵ beats in a day, 10 beats in an alpiday, named after heart and musical beats; b is not a prefix: the 10⁻⁵ prefix is l (lili), and 10⁻⁵ turn is ł (lil)
  - [mb](#milibeat): milibeat, a thousandth of a beat, 10⁻⁸ day, 864 SI microseconds
- [bpc](#beatpercentiday): a musical or heart beat per centiday, a tenth of a beat per miliday, 0.0♄ beats per minute (bp′), 100 beats per day
- [bpm](#beatpermiliday): a musical or heart beat per miliday, ten beats per centiday, 0.♄ beats per minute (bp′), 1000 beats per day
- [BMI](#bodymassindex): body mass index, Mg of body mass divided by height in zem squared (Mg/z²)
- B: bimester, two lunar months, 59 or 60 days, a sixth of a lunar year; uppercase like other groups of days; B and b are not prefixes but the bimester and the beat; the 10⁵ prefix is L (lakha)
- [b6](#base6): base6, senary, 6 digits written as counting rods, 𝍠 𝍮 𝍯 𝍰 𝍱 𝍭, whose number of horizontal strokes is the value of the digit; the first digit of a minute or second counts tens of minutes or seconds
- [b9](#base9): base9, nonary, 9 digits written as the astronomical symbols of the Sun and the eight planets, ☉ ☿ ♀ ♁ ♂ ♃ ♄ ♅ ♆; the first digit after a to🝰 with seconds appended counts tens of seconds
- [b10](#base10): base10, decimal, the digits 0 to 9
- [b24](#base24): base24, 24 digits written as the lowercase Greek letters α to ω; counts sid after a number of seconds or semuncia after a UTC offset
- [b25](#base25): base25, pentavigesimal, 25 digits written as Ogham letters; zero-based digits run from the Ogham space mark ( ) for 0 through ᚁ (Beith) for 1 to ᚘ (Ifin) for 24, and one-based digits put ᚙ (Eamhancholl) for 25 in place of the space mark; counts hours
- [calorie](#gravcalorie): calorie, 4 J, 16 Gez, the energy needed to lift a liter or quart (16 eggs) of water 1 zem, about 4.02 SI joules, the heat that warms 15 grains of water by 1 °C at about 17 °C; a Calorie, the unit on food labels, is 1000 calories or 16000 Gez; to remember it, 1 calorie is 4 J or 16 Gez, as 1 zem is 4 SI decimeters or 16 inches
- [candela](#deccandela): candela, a unit of luminous intensity, the brightness of a light source in one direction, 1 lumen per steradian, the same as an SI candela, roughly the brightness of a candle; it has no symbol, because cd reads as two prefixes
  - [lumen](#declumen): lumen, a unit of visible light, 1 candela times 1 steradian, the same as an SI lumen; 1 watt of green light with a frequency of 540 trillion SI hertz is about 714.4 lumens; 1 lumen per square zem is exactly 6.25 SI lux; it has no symbol, because l is lili and m is mili
- [o](#orth): orth, short for orthodrome (o), 𝜏*r*, a full circle; to remember it, a lowercase o looks like a circle, and an orthodrome, from Greek ὀρθός (orthós, straight) and δρόμος (drómos, course), is the straightest course around the Earth, a great circle; 10⁵ Mz, 40000 kilometers, nearly the circumference of the Earth, roughly the product of 𝜏 and the radius of the Earth, approximately the dividend of the surface area and the diameter of the Earth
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
- [Dec](#decmeasurementsystem): Dec measurement system, named after its eponymous prefix, dec; pronounced det͡s in IPA, or дэц in Cyrillic, like dec, the deciturn (đ); Dec is always capitalized when it names the measurement system, and dec is always lowercase when it names a deciturn: “Dec is a measurement system.” but “A dec is a deciturn.”; portmanteaus such as Decalendar and Decolor keep the letters Dec
- [°](#degree): degree, 1/360 turns, 𝜋/180 or 𝜏/360 radians
  - [c°](#compassdegree): compass degree
  - [g°](#greenwichdegrees): Greenwich degree, a longitude in degrees East (positive) or West (negative) of the Greenwich meridian, -180 to 180
  - [h°](#huedegree): hue degree
  - [°C](#degreecelsius): degree Celsius, the unit of temperature on the Celsius scale, which Dec does not redefine
- [e](#egg): egg, the weight or volume of 1 dz³ of water, 1000 grains or drops, 2 ounces, 64 SI grams or SI milliliters, a sixteenth of a quart
  - tablespoon: tablespoon, half an ounce, 250 grains or drops, 16 SI grams or SI milliliters
  - cup: cup, 4 eggs, 8 ounces, 4000 grains or drops, 256 SI grams or SI milliliters
  - pound: pound, 16 ounces of mass, 8000 grains, half the weight of a liter of water, 512 SI grams; with the pint, the only pair of units that separates mass from volume
  - pint: pint, 16 ounces of volume, 8000 drops, half a quart, 512 SI milliliters; the volume counterpart of the pound
  - quart: quart, also called a liter or a magnatad (1000 tads), 2 pounds or pints, 4 cups, 16 eggs, 32 ounces, 64 tablespoons, 16000 grains or drops, 1024 SI grams or SI milliliters; the three names are synonyms, like grain and drop
  - [liter](#decliter): liter, 1 quart, 4 cups, 16 eggs, 16000 drops, 1000 tads, 1.024 SI liters; redefined so that it is a whole number of cups and eggs; to remember it, 1 liter is 4 cups or 16 eggs, as 1 zem is 4 SI decimeters or 16 inches; it has no symbol, because l is lili
  - gallon: gallon, 4 quarts, 64 eggs, 64000 grains or drops, 4096 SI grams or SI milliliters
- [eot](#equationoftime): equation of time, ast − mst as a function of toy, about -9.8 to 11.4 milidays
- [g](#gutta): drop (gutta in Latin) or grain (granum in Latin), 64 SI microliters or 64 SI milligrams
  - [⚖︎](#massscales): scales (U+2696, followed by VS15 for text presentation), a mark for mass where a number of grains could also be read as a volume, as in ⚖︎: 500 g; where a volume is meant, cz³ is unambiguous, as in 500 cz³
  - smidgen: smidgen, 2 grains or drops, a thirty-second of a teaspoon, 0.128 SI grams or SI milliliters
  - pinch: pinch, 4 grains or drops, a sixteenth of a teaspoon, 0.256 SI grams or SI milliliters
  - dash: dash, 8 grains or drops, an eighth of a teaspoon, 0.512 SI grams or SI milliliters
  - tad: tad, 16 grains or drops, a quarter teaspoon, 1 gram of mass, a thousandth of a quart (a magnatad is a quart), 1.024 SI grams or SI milliliters
  - [gram](#decgram): gram, 1 tad, 16 grains, the weight of a thousandth of a liter of water, 1.024 SI grams; it has no symbol, because g is the grain or drop
  - barspoon: barspoon, 32 grains or drops, half a teaspoon, 2.048 SI grams or SI milliliters
  - teaspoon: teaspoon, 64 grains or drops, the weight or volume of (4 cz)³ of water, 4.096 SI grams or SI milliliters
  - [Mg](#magnagrain): magnagrain or magnadrop, 10³ grains or drops, 1 egg, 64 SI grams or 64 SI milliliters
  - [Hg](#hehagrain): hehagrain or hehadrop, 10⁶ grains or drops, 1 keg, 64 SI kilograms or 64 SI liters
- [Ge](#gravegg): gravegg, a unit of force, e×🜃, the weight of an egg, 18.3 e×z×p², about 0.63 SI newtons; a person whose mass is 1000 eggs weighs 1 MGe; to remember it, Ge begins the German Gewalt, force or power
  - newton: newton, a unit of force, 1.6 Ge, the weight of 100 grams, about 1.004 SI newtons; pushing with a force of 1 newton over a distance of 1 SI meter takes 1 joule; a liter of water weighs 10 newtons and a pound weighs 5 newtons; it has no symbol, because N is the nona prefix
- [Gab](#gravabeat): grav a beat, a unit of jerk, 1 🜃 per beat, 18.3 z×p³; smooth elevators keep their jerk below about 0.2 Gab; “a beat” means per beat, as in “60 miles an hour”; to remember it, “I have to admit… that jerk sure has the gift of gab”
- [Gez](#graveggzem): grav egg zem, also written 🜃ez, a unit of energy and torque, Ge×z, e×🜃×z, the energy needed to lift an egg 1 zem, 18.3 e×z²×p², about 0.25 SI joules; 4 Gez is a joule (J) and 16 Gez a calorie; in terms of torque, a foot-pound is 6 Gez; to remember it, Gez sounds like “gas”, and stepping on the gas pedal spends energy to accelerate; G is the typable form of 🜃, and the capital G keeps prefixed forms such as HGez from reading as Hg (keg)
- [🜃](#gravitas): grav, also written G, its typable form, as f is for ꊰ and l for ℓ, short for gravitās, Latin for heaviness, an Earth-based unit of acceleration, 18.3 mv per beat or 18.3 zem per beat squared, standard gravity rounded to within 0.01% (9.80665 SI meters per SI second squared); to remember it, gravitās (grav) is like “gravity”, and like vel and tar, it is a Latin clipping; 🜃 is the alchemical symbol for earth (U+1F703); the force of gravity on an egg is 1 gravegg (Ge), about 0.63 SI newtons; lifting an egg 1 zem takes 1 Gez (Ge×z), about 0.25 SI joules; 1 grav per beat is 1 Gab
- [S](#season): season, a group of one hundred days, 10 xún; S for season; the [cornucopia](https://en.wikipedia.org/wiki/Cornucopia), the horn of plenty overflowing with the fruits and vegetables of the autumn harvest, links the hundred days of a season with the harvest; S and s are unrelated, like B and b: S is the season and s the second, even though a season is 9 million seconds, just as B is the bimester and b the beat, even though a bimester is 5.9 or 6 million beats; formerly called cot (C, short for cotta), a name that now belongs to 10² turns in general (Ȼ, cott); before that written H and, earlier still, ﾲ, the halfwidth Hangul letter pieup (U+FFB2), which looks like a capital H with a line at the bottom and was inspired by Baek-il (백일), the Korean celebration of the first 100 days of a baby’s life, whose first letter is pieup (ㅂ), and 百日宴 (bǎi rì yàn), the Chinese banquet for the same occasion; bǎi (百) is the Pinyin form of the Chinese character for one hundred
  - [piS](#positiveintegerseason): positive integer season, ⌊pi🝰 / 100⌋, 0 to 3
  - [niS](#negativeintegerseason): negative integer season, ⌊ni🝰 / 100⌋, -4 to -1
- [𓂣](#cubit): cubit, 10/9 zem; the Egyptian hieroglyph of a forearm with the palm down (U+130A3), the length from elbow to fingertip that a cubit measures, and cubit comes from Latin cubitum, elbow; formerly the ell (ℓ), a symbol that now tells the lili (l) apart from 1 and I
  - [knot](#decknot): knot, a unit of speed, 1 cubit per beat, 1 nautical mile per hour, 10/9 miles per hour, within 0.01% of the original knot
  - [nautical mile](#decnauticalmile): nautical mile, 4000 cubits, 10/9 miles, 1/22500 orth, about 1778 SI meters, the distance traveled in an hour at 1 knot; 4% shorter than the original nautical mile, because an hour is 4% shorter than a semuncia
- [🝮](#dechour): hour, the alchemical symbol for hour (U+1F76E), a twenty-fifth of a day, 40 milidays, 60 minutes, 3600 seconds, 0.96 semuncia, 57.6 bem; written as one b25 digit; as a general turn, 🝮̵, a twenty-fifth of a turn, 4 cent, 40 mil
  - [𐆒](#semunciahour): semuncia, Latin for half an uncia, the Roman fraction 1/24 (U+10192), the conventional hour, a twenty-fourth of a day, 41.♄ milidays, 25/24 hours, 60 bem, 3600 SI seconds; as a turn, a twenty-fourth of a turn, 15 degrees; invariable, like quotidie; it was the heh (Hipparchian equinoctial hour), but heh is now only the short name of heha (Ħ), and Dec makes no sacrifices for units it replaces; it is not half an ounce: the ounce is half an egg
- [hex](#hexadecimal): hexadecimal, base 16
- [HSL](#huesaturationlightness): hue saturation lightness
- [HSV](#huesaturationvalue): hue saturation value
- [i](#inch): inch, a sixteenth of a zem, 25 millimeters
- [ISO](#internationalorganizationforstandardization): [International Organization for Standardization](https://en.wikipedia.org/wiki/International_Organization_for_Standardization), the body behind ISO 8601 dates such as 1970-01-01 (ISO month date) and 1970-W01-4 (ISO week date)
- [J](#gravjoule): joule, 4 Gez, the energy needed to lift a cup (4 eggs) of water 1 zem, about 1.004 SI joules, a quarter of a calorie
- [j](#jing): jīng (经), a full circle around the Earth moving North or South through both Poles, a measure of latitude; short for 经圈 (jīngquān), “meridian circle,” to emphasize a full circle rather than a meridian, which can be a half circle; an uppercase “J” without a serif is a vertical line drawn from top to bottom, like a jīng running from the North Pole to the South Pole, with a curve at the bottom where the jīng turns to come back up the other side of the Earth; although not the same as the jīng in Běijīng (北京) and Nánjīng (南京), jīng (经) is related to North (Běi) and South (Nán); on a loom, 经 is the warp, the threads that run lengthwise
  - [dj](#decijing): decijīng, 10⁻¹ jīng (经)
  - [mj](#milijing): milijīng, a thousandth of a jīng (经)
- [kelvin](#deckelvin): kelvin, a unit of temperature that starts at absolute zero, the same size as a degree Celsius, which Dec does not redefine; 0 °C is 273.15 kelvins; it has no symbol, because K is the keka prefix
- [a](#alpi): alpi, the 10⁻⁴ prefix, coined from अल्पक (alpaka), Sanskrit for minute, and alpaki, Polish for “of an alpaca”; a for alpi and arba (אַרְבַּע), Hebrew for four, for its four zeros; 10⁻⁴ day is an alpiday (a🝰), 10 beats; as a general turn, ⱥ (alp, short for alpiturn), 10⁻⁴ turn, a tenth of a mil; an alpizem, 10⁻⁴ zem, is about the width of a coarse alpaca hair; A, the 10⁴ prefix, is ayuta (अयुत), the Sanskrit myriad
- [l](#lili): lili, the 10⁻⁵ prefix, as in liliday (l🝰), the beat (b), and liliwěi (lw); also written ℓ to tell it apart from 1 and I; from Lilliputian, the Scandinavian lille and lilla (little), and 粒 (lì), Chinese for a grain or small particle; as a general turn, ł (lil, short for liliturn), 10⁻⁵ turn (as an angle, 0.0036 degrees, 13.5 arcseconds), a tenth of an alp; L, the 10⁵ prefix, is lakha, after the lakh (Sanskrit लक्ष, lakṣa), a hundred thousand
- [ly](#lightyear): light year, the distance light travels in 365.25 days, 23651826181452 Mz, about 0.23652 No
- [′](#decminute): minute, a fifteen-hundredth of a day, a sixtieth of an hour, 60 seconds, 0.♄ milidays, 0.96 bem, 57.6 SI seconds; written as one b6 digit followed by one b10 digit; the prime (′) can be a minute of time or of a coordinate; as a general turn, ′̵, a prime with a stroke, a fifteen-hundredth of a turn, 60 sec
  - [bem](#birunianequinoctialminute): Birunian equinoctial minute, a sixtieth of a semuncia, a fourteen-hundred-fortieth of a day, 0.♄η milidays, 25/24 minutes, 60 SI seconds
- [⬠](#pentaday): pentaday, a group of five days, half a xún, a pent of days; symbolized by a pentagon (⬠), which has five sides; its letter in acronyms is P, which is Ᵽ, five turns in general, without its stroke
  - [PoX](#pentadayofxun): pentaday of xún, 0 for 🝰oX 0 to 4 and 1 for 🝰oX 5 to 9
  - [PoB](#pentadayofbimester): pentaday of bimester, ⌊🝰oB / 5⌋, 0 to 11
  - [Pir](#pentadayinterquintilerange): pentaday interquintile range, 🝰oP 1 to 3, the three days between two lim
- [pascal](#decpascal): pascal, a unit of pressure, 1 milijoule per liter, 0.25 Ge/z², about 0.98 SI pascals; a magnapascal is 1 joule per liter, the pressure of a quarter zem or 4 inches of water; the pressure of 1 SI centimeter of water is 100 pascals; to remember it, 1 zem of water is 4 magnapascals or 16 inches of water, as 1 zem is 4 SI decimeters or 16 inches; it has no symbol, because P is the pent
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
- [t](#turn): turn, 360 degrees, 𝜏 or 2𝜋 radians; as a dimension, shared by quantities measured in turns, such as days (🝰) and vel (v); the stroke through the symbols of turn multiples and submultiples, like the crossbar of t, marks a general turn rather than a more specific unit such as a day; multiples are uppercase and submultiples lowercase, with or without the stroke; the stroke may be dropped when the bare letter is the same unit applied to days (ł can be written l, because the liliday is the ł of a day) or is not a Dec unit; a stroke alone is too easy to miss, so no stroked symbol shares its letter with an unrelated Dec unit, and prefixes, as in h🝰 or Mz, have no stroke; one letter serves each power of ten, uppercase for the multiple and lowercase for the submultiple, and each pair of names sets something big or plentiful against something small: D d (10^(±1), deka and deci), C c (10^(±2), cotta and centi), M m (10^(±3), magna and mili); A a (10^(±4), ayuta and alpi); L l (10^(±5), lakha and lili); H h (10^(±6), heha and hauhi); K k (10^(±7), keka and kauki); Z z (10^(±8), zena and zemi); N n (10^(±9), nona and nani); the names of multiples end in a and those of submultiples in i, each formed by adding that vowel to the short name (dek and deka, mil and mili, lakh and lakha); these long names are prefixes, as in deciday or magnazem, and the short names, such as cott, cent, heh, hauh, and nan, stand alone for general turns; all of them are invariable, like cent and mil; the letters draw on several sources: the SI deka and deci for D and d; the Roman numerals C and M; the Sanskrit ayuta (अयुत) for A, the lakh (लक्ष) for L, alpaka (अल्पक) for a, together with the Polish alpaki, “of an alpaca”, the Hebrew arba (אַרְבַּע), four, for the four zeros of A and a, and koṭi (कोटि) for K and k; Lilliputian, the Scandinavian lille and lilla (little), and the Chinese 粒 (lì), a grain or small particle, for l; the English zenzizenzizenzic, Robert Recorde’s word for the eighth power, for Z, and zem, short for zone equatorial meter, for z; the Egyptian hieroglyph for a million, the kneeling figure of Heh, for H, and the goddesses Hauhet and Kauket for h and k; and the Latin cotta and centi for C and c, magna and mille for M and m, and nona for N, with nani, from nano, Greek for dwarf, for n; B and b are not prefixes but the bimester and the beat
  - [ꊰ](#inverseturn): inverse turn, 1/t, also written f; ꊰ is a Yi syllable; the dimension shared by quotidie (q, Mq, p) and tar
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
- [v](#velocitas): vel, short for vēlōcitās, Latin for speed, ωr; to remember it, vēlōcitās (vel) is like “velocity”, and vélo is French for bicycle, and riding a bicycle is likely to be faster than walking; 1 orth per day, 1000 miles per hour (m/🝮), roughly 1.36 times the speed of sound
  - [Mv](#magnavel): magnavel, 10³ vel, *M*ωr, 1000 orth per day, 1 Mo per day, approximately 0.1544% of the speed of light
  - [mv](#milivel): milivel, mωr, 1 mile per hour (m/🝮), 1.6 kilometers per hour, 0.♂ meters per second, 1 zem per beat, approximately 0.136% of the speed of sound
- [ʌ](#tarditas): tar, short for tarditās, Latin for slowness, the inverse of a vel, 1/v, 🝰/o, b/Mz, a unit of slowness; to remember it, tarditās (tar) is like “tardy”, and moving across a tar pit is slow; vel and tar are three-letter Latin clippings that pair fast with slow; symbolized by an upside-down v (ʌ), because a tar turns a vel upside down; using the International Phonetic Alphabet, the English pronunciation of “[up](https://en.wiktionary.org/wiki/up#Pronunciation:~:29%3A%20/-,%CA%8Cp,-/%2C%20%5B%CA%8Cp%CC%9A%5D&text=%29%3A%20/-,%CA%8Cp,-/%2C%20%5B%CA%8C%CA%94p)” can be written as ʌp
- [volt](#decvolt): volt, a unit of voltage, 1 joule per coulomb, 1 watt per ampere, 1 Jab per Cab, about 1.003 SI volts; it has no symbol, because V and v differ only in case and v is the vel
  - [ampere](#decampere): ampere, a unit of electric current, 1 coulomb per second, 0.9 Cab, about 1.043 SI amperes; an ampere-hour is 3600 coulombs, about 0.14% larger than an SI ampere-hour; it has no symbol, because A is the ayuta prefix
  - [coulomb](#deccoulomb): coulomb, a unit of electric charge, the charge of exactly 6.25 × 10¹⁸ electrons, about 1.0014 SI coulombs; to remember it, 16 coulombs are the charge of 10²⁰ electrons; it has no symbol, because C is the cotta prefix
  - [Cab](#coulombabeat): coulomb a beat, the default unit of electric current, 1 coulomb per beat, 10/9 amperes, 6.25 × 10¹⁸ electrons per beat, about 1.16 SI amperes; a volt times a Cab is a Jab, as a volt times an ampere is a watt; to remember it, a cab carries passengers and charges them
  - [ohm](#decohm): ohm, a unit of electrical resistance, 1 volt per ampere, 1 watt per ampere squared, about 0.961 SI ohms; not to be confused with the om ([ॐ](#om)), a unit of length
- [watt](#gravwatt): watt, 1 J per second, 3.6 Gez per beat, 0.9 Jab, about 1.05 SI watts; an old 100 SI watt light bulb uses about 96 watts
- [Jab](#jouleabeat): joule a beat, the default unit of power, 1 J per beat, 4 Gez per beat, 10/9 watts, 73.2 e×z²×p³, about 1.16 SI watts; a person who eats 2000 Calories a day averages 80 Jab; “a beat” means per beat, as in “60 miles an hour”; to remember it, a jab is a quick burst of power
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
  - [z³](#cubiczem): cubic zem, 1 keg, the weight or volume of a cubic zem of water, 64 SI kilograms or SI liters, 62.5 liters, 1000 eggs, a million grains or drops, half a barrel
    - ton: ton, also called a tonne or metric ton, 16 kegs, 4 hogsheads, 1000 quarts or liters, 2000 pounds or pints, a million grams, 16 Hg, 1024 SI kilograms or SI liters
  - [dz³](#cubicdecizem): cubic decizem, 1000 drops, 64 SI milliliters, 2 ounces, 1 egg
  - [cz³](#cubiccentizem): cubic centizem, 1 drop, 64 SI microliters
  - [dz](#decizem): decizem, 10⁻¹ zem, 4 centimeters
  - [cz](#centizem): centizem, a hundredth of a zem, 4 millimeters
  - [mz](#milizem): milizem, a thousandth of a zem, 0.4 millimeters

Back to top

## References

General Conference on Weights and Measures (CGPM). 2026+228. *Resolution 5 of the 28th CGPM (2026): On the Technical Actions Needed to Ensure the Continuity of UTC*. International Bureau of Weights and Measures (BIPM). <https://doi.org/10.59161/CGPM2026RES5E>.

Hinnant, Howard. 2021+185. *`chrono`-Compatible Low-Level Date Algorithms*. <https://howardhinnant.github.io/date_algorithms>.

## Footnotes

## Reuse

[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[^1]: [Hinnant, Howard](https://howardhinnant.github.io). 2021+185. *`chrono`-Compatible Low-Level Date Algorithms*. <https://howardhinnant.github.io/date_algorithms.html>.
