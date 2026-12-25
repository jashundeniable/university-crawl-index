from uni_index.identity import choose_identity

def test_oxford_stays_oxford():
    assert choose_identity(
        ["oxford.ac.uk", "ox.ac.uk"],
        ["https://www.ox.ac.uk/"],
    ) == "oxford.ac.uk"

def test_website_host_beats_list_order():
    assert choose_identity(
        ["student.eit.edu.au", "eit.edu.au"],
        ["https://www.eit.edu.au/"],
    ) == "eit.edu.au"

def test_no_website_uses_shortest_name():
    assert choose_identity(["college.example.edu", "example.edu"], []) == "example.edu"

def test_tie_is_alphabetical_not_list_order():
    assert choose_identity(["b.example.edu", "a.example.edu"], []) == "a.example.edu"

def test_empty_is_none():
    assert choose_identity([], ["http://example.edu/"]) is None