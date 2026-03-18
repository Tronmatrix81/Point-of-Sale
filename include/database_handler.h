#ifndef DATABASE_HANDLER
#define DATABASE_HANDLER

#include <QsqlDatabase>
#include <QsqlQuery>
#include <QsqlError>
#include <QString>

class database_handler {
public:
    database_handler();

    // Function to open .db archive
    bool connect(const QString& filePath);

    // Quick function to make sure we can read tables
    void testQuery();

private:

    // Represents our active connection
    QSqlDatabase db;
};

#endif