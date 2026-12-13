@echo off
chcp 65001 >nul
setlocal
title 健康科普平台 · 一键启动所有服务

set "ROOT=%~dp0"

echo.
echo  ============================================================
echo    健康科普平台 HealthHub  ·  一键启动所有服务
echo    署名：王仕雄 2420505348
echo  ============================================================
echo.

rem ---------- 0. 检查 Node.js ----------
where node >nul 2>&1
if errorlevel 1 (
  echo  [错误] 未找到 node，请先安装 Node.js 再运行本脚本。
  echo.
  pause
  exit /b 1
)

rem ---------- 1. 检查三个工程的依赖，缺失则自动安装 ----------
for %%D in (final-server final-admin final-mobile) do (
  if not exist "%ROOT%%%D\node_modules" (
    echo  [安装依赖] %%D ...
    pushd "%ROOT%%%D"
    npm install
    popd
  )
)

rem ---------- 2. 后端 API 3000 ----------
netstat -ano | findstr ":3000" | findstr "LISTENING" >nul
if errorlevel 1 (
  echo  [启动] 后端 API .......... http://127.0.0.1:3000
  pushd "%ROOT%final-server"
  start "HealthHub-后端-3000" /MIN cmd /k node app.js
  popd
) else (
  echo  [跳过] 后端 3000 已在运行
)

rem ---------- 3. 移动端 H5 8081 ----------
netstat -ano | findstr ":8081" | findstr "LISTENING" >nul
if errorlevel 1 (
  echo  [启动] 移动端 H5 ......... http://127.0.0.1:8081/
  pushd "%ROOT%final-mobile"
  start "HealthHub-移动H5-8081" /MIN cmd /k node preview-server.js
  popd
) else (
  echo  [跳过] 移动端 H5 8081 已在运行
)

rem ---------- 4. PC 管理端 5173 ----------
netstat -ano | findstr ":5173" | findstr "LISTENING" >nul
if errorlevel 1 (
  echo  [启动] PC 管理端 ......... http://localhost:5173/
  pushd "%ROOT%final-admin"
  start "HealthHub-管理端-5173" /MIN cmd /k npm run dev
  popd
) else (
  echo  [跳过] PC 管理端 5173 已在运行
)

rem ---------- 5. 等待服务就绪 ----------
echo.
echo  正在等待服务就绪（约 6 秒）...
ping -n 7 127.0.0.1 >nul 2>&1

rem ---------- 6. 打开浏览器 ----------
start "" "http://127.0.0.1:8081/"
start "" "http://localhost:5173/"

echo.
echo  ============================================================
echo   三个服务已就绪，浏览器已打开，请查看：
echo.
echo     ★ 移动端 H5 ： http://127.0.0.1:8081/
echo     ★ PC 管理端 ： http://localhost:5173/   ^(admin / admin123^)
echo       后端 API   ： http://127.0.0.1:3000
echo.
echo   注意：PC 端请用 localhost，不要用 127.0.0.1。
echo   停止服务：直接关闭三个名为 HealthHub-* 的命令行窗口即可。
echo  ============================================================
echo.
pause
