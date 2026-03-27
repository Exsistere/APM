import apm

pipeline = apm.sdk.load("rag_chatbotv1")

user = ""
while user != "exit":
    query=str(input("User:"))
    result = pipeline.execute(query = query, doc_path = r"C:\Users\Qb\OneDrive\Desktop\APM documentation and resources\SGn-2161PG_Controls_product_guide.pdf" )    
    print("Bot:",result["output"].text)
