from app.diff_parser import added_lines

PATCH = """@@ -1,3 +1,4 @@
 line one
+new line
 line two
-old line
+replacement"""

def test_added_lines_numbers():
    assert added_lines(PATCH) == {2: "new line", 4: "replacement"}
