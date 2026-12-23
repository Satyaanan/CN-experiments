@echo off
echo ===== ipconfig =====
ipconfig
echo.
echo ===== ipconfig /all =====
ipconfig /all
echo.
echo ===== ping 127.0.0.1 =====
ping 127.0.0.1
echo.
echo ===== ping 192.168.1.1 =====
ping 192.168.1.1
echo.
echo ===== ping 8.8.8.8 =====
ping 8.8.8.8
echo.
echo ===== nslookup google.com =====
nslookup google.com
echo.
echo ===== tracert google.com =====
tracert google.com
echo.
echo ===== getmac =====
getmac
pause