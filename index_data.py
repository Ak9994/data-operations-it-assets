from elasticsearch import Elasticsearch

client = Elasticsearch(
    "https://eslearningbasics-d62005.es.asia-south1.gcp.elastic.cloud:443",
    api_key="YOUR_API_KEY"
)

index_name = "osdemo_index"

mappings = {
    "properties": {
        "text": {
            "type": "semantic_text"
        }
    }
}

mapping_response = client.indices.put_mapping(index=index_name, body=mappings)
print(mapping_response)