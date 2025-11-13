# generated from ament/cmake/core/templates/nameConfig.cmake.in

# prevent multiple inclusion
if(_delto_3f_driver_CONFIG_INCLUDED)
  # ensure to keep the found flag the same
  if(NOT DEFINED delto_3f_driver_FOUND)
    # explicitly set it to FALSE, otherwise CMake will set it to TRUE
    set(delto_3f_driver_FOUND FALSE)
  elseif(NOT delto_3f_driver_FOUND)
    # use separate condition to avoid uninitialized variable warning
    set(delto_3f_driver_FOUND FALSE)
  endif()
  return()
endif()
set(_delto_3f_driver_CONFIG_INCLUDED TRUE)

# output package information
if(NOT delto_3f_driver_FIND_QUIETLY)
  message(STATUS "Found delto_3f_driver: 0.0.1 (${delto_3f_driver_DIR})")
endif()

# warn when using a deprecated package
if(NOT "" STREQUAL "")
  set(_msg "Package 'delto_3f_driver' is deprecated")
  # append custom deprecation text if available
  if(NOT "" STREQUAL "TRUE")
    set(_msg "${_msg} ()")
  endif()
  # optionally quiet the deprecation message
  if(NOT ${delto_3f_driver_DEPRECATED_QUIET})
    message(DEPRECATION "${_msg}")
  endif()
endif()

# flag package as ament-based to distinguish it after being find_package()-ed
set(delto_3f_driver_FOUND_AMENT_PACKAGE TRUE)

# include all config extra files
set(_extras "")
foreach(_extra ${_extras})
  include("${delto_3f_driver_DIR}/${_extra}")
endforeach()
