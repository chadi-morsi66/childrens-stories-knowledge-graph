from rdflib import Graph, Literal, Namespace, RDF, URIRef
 

Stories=Graph()

graph1 = Graph()
graph1.parse("BNF.ttl", format="turtle")

graph2 = Graph()
graph2.parse("wiki.ttl", format="turtle")

graph3 = Graph()
graph3.parse("WritersDb.ttl", format="turtle")

graph4 = Graph()
graph4.parse("stories_to_film.ttl", format="turtle")


Stories+= graph1
Stories+= graph2
Stories += graph3
Stories += graph4

G1=Stories.serialize(format="turtle")
print(G1)




