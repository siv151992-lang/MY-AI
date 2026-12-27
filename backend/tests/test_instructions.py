from app.hub.instructions import MAX_CHARS, TEMPLATE


def test_template_covers_the_modules_and_fits_the_limit():
    assert len(TEMPLATE) < MAX_CHARS
    for must in ("verified fact, an assumption, an estimate or an opinion",   # Module 01
                 "1. Understand", "5. Verify", "6. Improve",                    # Module 02
                 "Keep your private reasoning private",
                 "Ask my permission before any consequential external action",
                 "1. Objective  2. Analysis  3. Recommended solution"):
        assert must in TEMPLATE, must
