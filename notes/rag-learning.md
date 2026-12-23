# RAG Learning Notes

Lessons from building DocuBot:

1. Retrieval quality decides answer quality. If the right chunk is not retrieved, the LLM cannot answer correctly.
2. Chunk size is a trade-off: small chunks are precise but lose context, large chunks keep context but add noise.
3. Overlap prevents sentences at chunk boundaries from being cut in half.
4. Always test with questions the document cannot answer; a good system refuses instead of inventing.
5. Embeddings must use the same model for documents and questions.
