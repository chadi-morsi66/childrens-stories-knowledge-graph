from rdflib import Graph, Literal, Namespace, RDF, URIRef
import csv

# Create a new RDF graph
WritersGraph = Graph()

# Define the namespaces
rdf = Namespace("http://www.w3.org/1999/02/22-rdf-syntax-ns#")
custom_ns = Namespace("http://Stories.com/ontology#")
dbp=Namespace("http://dbpedia.org/property/")
rdfs=Namespace("http://www.w3.org/2000/01/rdf-schema#")
dbo=Namespace("http://dbpedia.org/ontology/")
dbp=Namespace("http://dbpedia.org/property/")
dct=Namespace("http://purl.org/dc/terms/")
foaf= Namespace("http://xmlns.com/foaf/0.1/")
dbr=Namespace("http://dbpedia.org/resource/>")
yago=Namespace("http://dbpedia.org/class/yago/")
dbc=Namespace("http://dbpedia.org/resource/Category:")


# Bind the namespaces to the graph
WritersGraph.bind("rdf", rdf)
WritersGraph.bind("custom", custom_ns)

# Load data from the CSV file
csv_file = r"Writers_db.csv"  # Replace with your CSV file path

with open(csv_file, "r", encoding="utf-8") as file:
    csv_reader = csv.DictReader(file)
    results = [row for row in csv_reader]

# Process the query results and add triples to the graph
for result in results:
    subject_uri = URIRef(result["writer"])
    object_literal = Literal(result["name"])

    WritersGraph.add((subject_uri, rdf.type, custom_ns.writer))
    WritersGraph.add((subject_uri, foaf.name, object_literal))

# Serialize the RDF graph
serialized_graph = WritersGraph.serialize("WritersDb.ttl",format="turtle")

# Print the serialized graph
print(serialized_graph)
