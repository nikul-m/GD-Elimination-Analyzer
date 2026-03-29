cmake_minimum_required(VERSION 3.21)
project(gd-elimination-analyzer VERSION 1.0.0)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if (NOT DEFINED ENV{GEODE_SDK})
    message(FATAL_ERROR "Set GEODE_SDK to your Geode SDK path before configuring.")
endif()

list(APPEND CMAKE_PREFIX_PATH "$ENV{GEODE_SDK}")
find_package(Geode REQUIRED)

add_library(${PROJECT_NAME} SHARED
    src/main.cpp
)

setup_geode_mod(${PROJECT_NAME})
