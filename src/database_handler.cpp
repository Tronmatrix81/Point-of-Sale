#include "database_handler.h"
#include <QDebug> // Print console logs
#include <QVariant> // Handle SQL returns

database_handler::database_handler() {
    // Tell QT which driver to use
    db = QSqlDatabse::addDatabase("QSQLITE");
}