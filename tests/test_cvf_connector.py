from src.connectors.cvf_connector import CVFConnector, _CVFListParser


def test_listing_pdf_links_stay_with_their_papers():
    parser = _CVFListParser()
    parser.feed("""
    <dl>
      <dt class="ptitle"><a href="/content/first.html">First Paper</a></dt>
      <dd><a>Ada Example</a> · <a>Bo Example</a></dd>
      <dd>[<a href="/content/CVPR2025/papers/first.pdf">pdf</a>]
          [<a href="https://arxiv.org/abs/2503.21761">arXiv</a>]
          <div class="link2">BibTeX metadata</div></dd>
      <dt class="ptitle"><a href="/content/second.html">Second Paper</a></dt>
      <dd><a>Cy Example</a></dd>
      <dd>[<a href="content/CVPR2025/papers/second.pdf">pdf</a>]
          <div class="link2">BibTeX metadata</div></dd>
    </dl>
    """)

    papers = [
        CVFConnector._record_to_paper(record, "CVPR", "A*", 2025)
        for record in parser.papers
    ]
    assert [
        (paper.title, paper.authors, paper.pdf_url) for paper in papers if paper
    ] == [
        (
            "First Paper",
            ["Ada Example", "Bo Example"],
            "https://openaccess.thecvf.com/content/CVPR2025/papers/first.pdf",
        ),
        (
            "Second Paper",
            ["Cy Example"],
            "https://openaccess.thecvf.com/content/CVPR2025/papers/second.pdf",
        ),
    ]
