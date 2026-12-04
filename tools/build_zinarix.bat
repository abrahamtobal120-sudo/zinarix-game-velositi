@echo off
rem Zinarix Velocity - build sin admin con MSVC portatil (%USERPROFILE%\msvc-portable)
call "%USERPROFILE%\msvc-portable\msvc\setup_x64.bat"
set CMAKE_POLICY_VERSION_MINIMUM=3.5
set PATH=%APPDATA%\Python\Python311\Scripts;%PATH%
cd /d "%~dp0..\stuntrally3"
conan remote add rigs-of-rods-deps https://conan.cloudsmith.io/rigs-of-rods/deps/ -f
conan install . -b missing -pr:b="%~dp0zinarix-profile" -pr="%~dp0zinarix-profile" -of build || exit /b 1
cmake --preset conan-release -DCMAKE_INSTALL_PREFIX=redist -DCREATE_CONTENT_FOLDER=ON || exit /b 1
cd build
ninja %* || exit /b 1
echo BUILD OK
