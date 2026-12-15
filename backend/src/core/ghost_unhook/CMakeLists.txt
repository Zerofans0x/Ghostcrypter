cmake_minimum_required(VERSION 3.15)
project(GhostUnhook VERSION 1.0.0)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_library(unhook SHARED
    unhook.cpp
    unhook.h
)

# Target properties - no debug info, small size
set_target_properties(unhook PROPERTIES
    OUTPUT_NAME "unhook"
    PREFIX ""
)

# Link Windows libs
target_link_libraries(unhook PRIVATE
    Psapi
    Amsi
)

# Optimize for size
if(MSVC)
    set_target_properties(unhook PROPERTIES
        COMPILE_FLAGS "/Ob2 /Oi /Ot"
        LINK_FLAGS "/OPT:REF /OPT:ICF /LTCG"
    )
endif()
