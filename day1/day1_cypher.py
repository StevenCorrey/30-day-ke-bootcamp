from neo4j import GraphDatabase

# YOUR SANDBOX CREDENTIALS (get from https://sandbox.neo4j.com → New Sandbox → No Auth → Copy Bolt URL + password)
URI = "bolt://34.201.38.168:7687"  # Replace with your bolt URL
USERNAME = "neo4j"
PASSWORD = "sister-mechanism-nut"  # Replace

driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))

def create_graph(tx):
    tx.run("""
    CREATE (elon:Person {name: "Elon Musk", role: "CEO"})
    CREATE (xai:Company {name: "xAI", product: "Grok"})
    CREATE (grok:AI {name: "Grok-4", capability: "Knowledge Engineer Trainer"})
    CREATE (elon)-[:FOUNDED]->(xai)
    CREATE (xai)-[:BUILDS]->(grok)
    """)

with driver.session() as session:
    session.execute_write(create_graph)

print("🚀 DAY 1 GRAPH CREATED: Elon → xAI → Grok-4")
driver.close()