
def retrieve(query, vectordb, top_k=10):
    return vectordb.similarity_search(query, k=top_k)
