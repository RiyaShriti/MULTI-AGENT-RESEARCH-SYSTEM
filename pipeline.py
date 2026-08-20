from agents import writer_chain, critic_chain
from tools import web_search, scrape_url


def run_research_pipeline(topic: str) -> dict:
    state = {}

    # ==========================================
    # STEP 1 - WEB SEARCH
    # ==========================================

    print("\n" + "=" * 50)
    print("STEP 1 - SEARCHING THE WEB...")
    print("=" * 50)

    search_result = web_search.invoke(topic)

    state["search_results"] = search_result

    print("\nSEARCH RESULTS:\n")
    print(state["search_results"])


    # ==========================================
    # STEP 2 - SCRAPE TOP RESULT
    # ==========================================

    print("\n" + "=" * 50)
    print("STEP 2 - SCRAPING TOP RESOURCE...")
    print("=" * 50)

    # Find the first URL from Tavily results
    first_url = None

    for line in state["search_results"].splitlines():
        if line.startswith("URL:"):
            first_url = line.replace("URL:", "").strip()
            break

    if first_url:
        scraped_content = scrape_url.invoke(first_url)
    else:
        scraped_content = "No URL was found in the search results."

    state["scraped_content"] = scraped_content

    print("\nSCRAPED CONTENT:\n")
    print(state["scraped_content"])


    # ==========================================
    # STEP 3 - WRITER
    # ==========================================

    print("\n" + "=" * 50)
    print("STEP 3 - WRITER IS DRAFTING THE REPORT...")
    print("=" * 50)

    research_combined = (
        f"Search Results:\n{state['search_results']}\n\n"
        f"Detailed Scraped Content:\n{state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\nREPORT:\n")
    print(state["report"])


    # ==========================================
    # STEP 4 - CRITIC
    # ==========================================

    print("\n" + "=" * 50)
    print("STEP 4 - CRITIC IS REVIEWING THE REPORT...")
    print("=" * 50)

    state["feedback"] = critic_chain.invoke({
        "report": state["report"]
    })

    print("\nCRITIC FEEDBACK:\n")
    print(state["feedback"])


    return state


if __name__ == "__main__":
    topic = input("\nEnter a research topic: ")
    result = run_research_pipeline(topic)

    print("\nResearch completed successfully.")