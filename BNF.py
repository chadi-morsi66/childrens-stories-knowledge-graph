from rdflib import Graph, Literal, Namespace, RDF, URIRef
import csv

# Create a new RDF graph
graph_bnf = Graph()

# Define the namespaces
rdf = Namespace("http://www.w3.org/1999/02/22-rdf-syntax-ns#")
bnf_onto = Namespace("http://data.bnf.fr/ontology/bnf-onto/")
foaf = Namespace("http://xmlns.com/foaf/0.1/")
frbr_rda = Namespace("http://rdvocab.info/uri/schema/FRBRentitiesRDA/")
rdfs = Namespace("http://www.w3.org/2000/01/rdf-schema#")
rdagroup2elements = Namespace("http://rdvocab.info/ElementsGr2/")

# Bind the namespaces to the graph
graph_bnf.bind("rdf", rdf)
graph_bnf.bind("bnf-onto", bnf_onto)
graph_bnf.bind("foaf", foaf)
graph_bnf.bind("frbr-rda", frbr_rda)
graph_bnf.bind("rdfs", rdfs)
graph_bnf.bind("rdagroup2elements", rdagroup2elements)



# Load data from a CSV file
csv_file = r"BNF.csv"  # Replace with your CSV file path

with open(csv_file, "r", encoding="utf-8") as file:
    csv_reader = csv.DictReader(file)
    results = [row for row in csv_reader]

# Process the query results and add triples to the graph
for result in results:
    author_uri = URIRef(result["person"])
    d_literal = Literal(result["d"], lang="fr")
    name=Literal(result["name"])

    graph_bnf.add((author_uri, rdagroup2elements.biographicalInformation, d_literal))
    graph_bnf.add((author_uri, foaf.name, name))

# Serialize the RDF graph
serialized_graph = graph_bnf.serialize(format="turtle")

# Print the serialized graph
print(serialized_graph)
