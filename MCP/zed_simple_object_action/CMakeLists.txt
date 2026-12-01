cmake_minimum_required(VERSION 3.8)
project(zed_simple_object_action)

find_package(ament_cmake REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(std_msgs REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "action/GoToDetectedObject.action"
  DEPENDENCIES geometry_msgs std_msgs
)

install(PROGRAMS
  scripts/go_to_detected_object_server.py
  scripts/go_to_detected_object_client.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_export_dependencies(rosidl_default_runtime)
ament_package()
