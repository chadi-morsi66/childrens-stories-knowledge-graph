from rdflib import Graph, Literal, Namespace, RDF, URIRef
import csv

# Create a new RDF graph
db_graph = Graph()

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
db_graph.bind("rdf", rdf)
db_graph.bind("custom", custom_ns)

# Load data from the CSV file
csv_file = r"story_to_movie.csv"  # Replace with your CSV file path

with open(csv_file, "r", encoding="utf-8") as file:
    csv_reader = csv.DictReader(file)
    results = [row for row in csv_reader]

# Process the query results and add triples to the graph
for result in results:
    subject_uri = URIRef(result["movie"])
    object_literal = Literal(result["title"])

    db_graph.add((subject_uri, rdf.type, custom_ns.Movie))
    db_graph.add((subject_uri, custom_ns.title, object_literal))

# Serialize the RDF graph
serialized_graph = db_graph.serialize("stories_to_film.ttl",format="turtle")

# Print the serialized graph
print(serialized_graph)
