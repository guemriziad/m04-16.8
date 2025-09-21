from sqlalchemy import create_engine, MetaData, Table, select


engine = create_engine('sqlite:///books.db')
connection = engine.connect()

metadata = MetaData()
book = Table('book', metadata, autoload_with=engine)

query = select(book.c.title).order_by(book.c.title)

results = connection.execute(query)
for row in results:
    print(row.title)

connection.close()
