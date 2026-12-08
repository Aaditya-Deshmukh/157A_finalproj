from contextlib import contextmanager

from flask import current_app, g
from mysql.connector import Error, connect


def connection():
    if "mysql" not in g:
        g.mysql = connect(**current_app.config["MYSQL"], autocommit=True)
    return g.mysql


def close(error=None):
    conn = g.pop("mysql", None)
    if conn is not None:
        try:
            conn.close()
        except Error as close_error:
            current_app.logger.warning("MySQL connection close failed (code %s)", close_error.errno)


@contextmanager
def transaction():
    conn = connection()
    conn.start_transaction(isolation_level="READ COMMITTED")
    try:
        yield
        conn.commit()
    except Exception:
        try:
            conn.rollback()
        except Error as rollback_error:
            current_app.logger.warning("MySQL rollback failed (code %s)", rollback_error.errno)
            close()
        raise


def select(sql, parameters=()):
    with connection().cursor(dictionary=True, buffered=True) as cursor:
        cursor.execute(sql, parameters)
        return cursor.fetchall()


def one(sql, parameters=()):
    with connection().cursor(dictionary=True, buffered=True) as cursor:
        cursor.execute(sql, parameters)
        return cursor.fetchone()


def execute(sql, parameters=()):
    with connection().cursor() as cursor:
        cursor.execute(sql, parameters)
        return cursor.lastrowid
