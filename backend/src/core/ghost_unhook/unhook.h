#pragma once
#include <windows.h>
#include <stdint.h>

// Function declarations - will be exported
extern "C" {
    __declspec(dllexport) void WINAPI UnhookAmsi();
    __declspec(dllexport) void WINAPI UnhookEtw();
    __declspec(dllexport) void WINAPI UnhookNtQsi();
    __declspec(dllexport) BOOL WINAPI InitializeUnhooks();
    __declspec(dllexport) void WINAPI CleanupUnhooks();
}
