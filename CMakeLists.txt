cmake_minimum_required(VERSION 3.19)
project(trainPlanner LANGUAGES CXX)

find_package(Qt6 6.5 REQUIRED COMPONENTS Core Widgets Svg SvgWidgets)

qt_standard_project_setup()

set(CMAKE_AUTORCC ON)

qt_add_executable(trainPlanner
    WIN32 MACOSX_BUNDLE
    main.cpp
    mainwindow.cpp
    mainwindow.h
    mainwindow.ui
    resources.qrc
    graph.cpp
    graph.h
)

target_link_libraries(trainPlanner
    PRIVATE
        Qt::Core
        Qt::Widgets
        Qt6::Svg
        Qt6::SvgWidgets
)

install(TARGETS trainPlanner
    BUNDLE  DESTINATION .
    RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
    LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
)

qt_generate_deploy_app_script(
    TARGET trainPlanner
    OUTPUT_SCRIPT deploy_script
    NO_UNSUPPORTED_PLATFORM_ERROR
)
install(SCRIPT ${deploy_script})
