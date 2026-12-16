cmake_minimum_required(VERSION 3.15)
project(GhostUnhook VERSION 1.0.0)

# C++ Standard
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Define the shared library
add_library(unhook SHARED
    unhook.cpp
)

# ⚠️ FIX: Add the source directory to include paths
target_include_directories(unhook PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}")

# Target properties - no debug info, small size
set_target_properties(unhook PROPERTIES
    OUTPUT_NAME "unhook"
    PREFIX ""
)

# Link Windows libs (remove amsi.h dependency - not needed)
target_link_libraries(unhook PRIVATE
    kernel32
    psapi
)

# Optimize for size (Release mode)
if(MSVC)
    set_target_properties(unhook PROPERTIES
        COMPILE_FLAGS "/Ob2 /Oi /Ot /Gy"
        LINK_FLAGS "/OPT:REF /OPT:ICF /LTCG"
    )
endif()
