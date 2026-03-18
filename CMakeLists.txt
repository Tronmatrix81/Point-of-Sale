# Encuentra el paquete de Qt y añade el componente Sql
find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets Sql)

# Al enlazar las librerías al final de tu CMakeLists, asegúrate de incluir Qt6::Sql
target_link_libraries(PuntoDeVentaPOS PRIVATE Qt6::Core Qt6::Gui Qt6::Widgets Qt6::Sql)