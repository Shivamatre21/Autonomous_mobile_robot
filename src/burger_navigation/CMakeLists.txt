cmake_minimum_required(VERSION 3.8)
project(burger_navigation)

find_package(ament_cmake REQUIRED)
find_package(nav2_map_server REQUIRED)
find_package(nav2_amcl REQUIRED)

install(DIRECTORY maps
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
