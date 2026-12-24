from rdflib import Graph, Literal, Namespace, RDF, URIRef
import csv
# Create a new RDF graph
graph1 = Graph()

# Define the namespaces
rdf = Namespace("http://www.w3.org/1999/02/22-rdf-syntax-ns#")
custom_ns = Namespace("http://Stories.com/ontology#")
wd = Namespace("http://www.wikidata.org/entity/")
wds = Namespace("http://www.wikidata.org/entity/statement/")
wdv = Namespace("http://www.wikidata.org/value/")
wdt = Namespace("http://www.wikidata.org/prop/direct/")
wikibase = Namespace("http://wikiba.se/ontology#")
p = Namespace("http://www.wikidata.org/prop/")
ps=Namespace("http://www.wikidata.org/prop/statement/")
pq=Namespace("http://www.wikidata.org/prop/qualifier/")
rdfs= Namespace("http://www.w3.org/2000/01/rdf-schema#")
bd= Namespace("http://www.bigdata.com/rdf#")


# Bind the namespaces to the graph
graph1.bind("rdf", rdf)
graph1.bind("custom", custom_ns)

# Load data from the CSV file
csv_file = r"animation_studios.csv"  # Replace with your CSV file path

with open(csv_file, "r", encoding="utf-8") as file:
    csv_reader = csv.DictReader(file)
    results = [row for row in csv_reader]

# Process the query results and add triples to the graph
for result in results:
    subject_uri = URIRef(result["studio"])
    object_literal = Literal(result["studioLabel"])

    graph1.add((subject_uri, rdf.type, custom_ns.studio))
    graph1.add((subject_uri, rdfs.StudioLabel, object_literal))

# Serialize the RDF graph
serialized_graph = graph1.serialize(format="turtle")

# Print the serialized graph
print(serialized_graph)



# Create a new RDF graph
graph2 = Graph()

# Define the namespaces
rdf = Namespace("http://www.w3.org/1999/02/22-rdf-syntax-ns#")
custom_ns = Namespace("http://Stories.com/ontology#")

# Bind the namespaces to the graph
graph2.bind("rdf", rdf)
graph2.bind("custom", custom_ns)

# Load data from the CSV file
csv_file = r"m_studio.csv"  # Replace with your CSV file path

with open(csv_file, "r", encoding="utf-8") as file:
    csv_reader = csv.DictReader(file)
    results = [row for row in csv_reader]

# Process the query results and add triples to the graph
for result in results:
    subject_uri = URIRef(result["movie"])
    object_literal = Literal(result["movieLabel"])
    studio=URIRef(result["studio"])

    graph2.add((subject_uri, rdf.type, custom_ns.movie))
    graph2.add((subject_uri, rdfs.label, object_literal))
    graph2.add((subject_uri, wdt.P272, studio))

# Serialize the RDF graph
serialized_graph2 = graph2.serialize(format="turtle")

# Print the serialized graph
print(serialized_graph2)



# Create a new RDF graph
graph3 = Graph()

# Define the namespaces
rdf = Namespace("http://www.w3.org/1999/02/22-rdf-syntax-ns#")
custom_ns = Namespace("http://Stories.com/ontology#")

# Bind the namespaces to the graph
graph3.bind("rdf", rdf)
graph3.bind("custom", custom_ns)

# Load data from the CSV file
csv_file = r"WritersBooks.csv"  # Replace with your CSV file path

with open(csv_file, "r", encoding="utf-8") as file:
    csv_reader = csv.DictReader(file)
    results = [row for row in csv_reader]

# Process the query results and add triples to the graph
for result in results:
    subject_uri = URIRef(result["book"])
    object_literal = Literal(result["title"])
    label=Literal(result["name"])

    graph3.add((subject_uri, rdf.type, custom_ns.book))
    graph3.add((subject_uri, rdfs.label, object_literal))
    graph3.add((subject_uri, custom_ns.writer, label))

# Serialize the RDF graph
serialized_graph3 = graph3.serialize(format="turtle")

# Print the serialized graph
print(serialized_graph3)


merged_graph = Graph()


# Merge the graphs into the merged_graph
merged_graph += graph1
merged_graph += graph2
merged_graph += graph3

# Save the merged graph to a file in Turtle format
merged_graph.serialize("wiki.ttl",format="turtle")

print(merged_graph.serialize(format="turtle"))
