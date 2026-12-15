#pragma once
#include <Windows.h>
#include <stdint.h>

// Function declarations - will be exported
extern "C" {
    __declspec(dllexport) void WINAPI UnhookAmsi();
    __declspec(dllexport) void WINAPI UnhookEtw();
    __declspec(dllexport) void WINAPI UnhookNtQsi();
    __declspec(dllexport) BOOL WINAPI InitializeUnhooks();
    __declspec(dllexport) void WINAPI CleanupUnhooks();
}

// Internal helpers
typedef NTSTATUS (WINAPI *PNT_QUERY_SYSTEM_INFORMATION)(
    ULONG SystemInformationClass,
    PVOID SystemInformation,
    ULONG SystemInformationLength,
    PULONG ReturnLength
);

typedef HRESULT (WINAPI *PAMSI_SCAN_BUFFER)(
    PCWSTR szName,
    LPCVOID buf,
    ULONG32 len,
    DWORD dwAmsiSource,
    PVOID pContext,
    DWORD dwFlags,
    PBOOL pbInfected,
    PVOID *ppvContext,
    PULONG32 pdwSize);
