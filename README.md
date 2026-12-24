# Children's stories knowledge graph

A knowledge graph of children's literature and its film adaptations, built from open linked data. Coursework for the Master's in Artificial Intelligence and Cognitive Science (IDMC, Université de Lorraine), February 2024. Author: Chadi Morsi.

## What it does

1. Queries three open sources with SPARQL: BnF (French writers for young readers), DBpedia and Wikidata (books, films, animation studios).
2. Builds one RDF graph per script in Python with rdflib.
3. Merges the four graphs with `Stories_KnowledgeGraph.py`.
4. Adds classes and object properties in Protégé: `Wrote` / `WrittenBy` and `Produced` / `ProducedBy`.

The final graph, `Children stories.ttl`, contains 12,268 triples.

## Files

| File | Content |
|---|---|
| `Report Stories Knowledge Graph.DOCX` | Method and SPARQL queries |
| `BNF.py`, `Wikidata.py`, `Writers_db.py`, `stroies_to_film.py` | Turn query results into RDF graphs |
| `BNF.ttl`, `wiki.ttl`, `WritersDb.ttl`, `stories_to_film.ttl` | The four source graphs |
| `Stories_KnowledgeGraph.py` | Merges the four graphs |
| `Children stories.ttl` | Final graph, edited in Protégé |

## Run it

```
pip install rdflib
python Stories_KnowledgeGraph.py
```

The CSV exports of the SPARQL results are not included, so the four source scripts need the queries in the report to be run again first. The merge script works with the files here.

Data: BnF (data.bnf.fr), DBpedia, Wikidata.
