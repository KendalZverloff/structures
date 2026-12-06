p = native("io.prettyPrint", ["a", "b"]);
u = native("io.uglyPrint", ["a", "b"]);

p("hello", 42);
p(3.5, false);
p([1, 2, 3], "a list");
p({"name": "kendal", "age": 20}, null);
p([1, [2, "deep"]], true);

u("hello world", "second string");
u([1, 2], {"k": "v"});
u("no spaces here", "");
