import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase): 
	def test_props_to_html_no_props(self):
		node = HTMLNode(props={})
		self.assertEqual(node.props_to_html(), "")

	def test_props_to_html_single_prop(self):
		node = HTMLNode(props={"href": "https://www.boot.dev"})
		self.assertEqual(node.props_to_html(), ' href="https://www.boot.dev"')

	def test_props_to_html_multiple_props(self):
		node = HTMLNode(props={"href": "https://www.boot.dev", "target": "_blank"})
		self.assertEqual(node.props_to_html(), ' href="https://www.boot.dev" target="_blank"')

	def test_constructor_defaults(self):
		node = HTMLNode()
		self.assertIsNone(node.tag)
		self.assertIsNone(node.value)
		self.assertIsNone(node.children)
		self.assertIsNone(node.props)

	def test_repr(self):
		node = HTMLNode(
			"p",
			"What a strange world",
			None,
			{"class": "primary"},
		)
		self.assertEqual(
			node.__repr__(),
			"HTMLNode(p, What a strange world, children: None, {'class': 'primary'})",
		) 

	def test_leaf_to_html_p(self):
		node = LeafNode("p", "Hello, world!")
		self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

	def test_leaf_to_html_a(self):
		node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
		self.assertEqual(node.to_html(), '<a href="https://www.google.com">Click me!</a>')

	def test_leaf_to_html_no_tags(self):
		node = LeafNode(None, "Raw text")
		self.assertEqual(node.to_html(), "Raw text")

	def test_leaf_to_html_missing_value(self):
		node = LeafNode("p", "Hello")
		node.value = None
		with self.assertRaises(ValueError):
			node.to_html()

	def test_leaf_to_html_with_multiple_props(self):
		node = LeafNode("div", "Content", {"class": "container", "data-id": "123"})
		self.assertEqual(node.to_html(),'<div class="container" data-id="123">Content</div>')


	def test_to_html_with_children(self):
		child_node = LeafNode("span", "child")
		parent_node = ParentNode("div", [child_node])
		self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

	def test_to_html_with_grandchildren(self):
		grandchild_node = LeafNode("b", "grandchild")
		child_node = ParentNode("span", [grandchild_node])
		parent_node = ParentNode("div", [child_node])
		self.assertEqual(parent_node.to_html(), "<div><span><b>grandchild</b></span></div>")

	def test_to_html_with_multiple_children(self):
		node = ParentNode("p",[LeafNode("b", "Bold text"), LeafNode(None, "Normal text"), LeafNode("i", "italic text"), LeafNode(None, "Normal text")])
		self.assertEqual(node.to_html(), "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>")

	def test_to_html_missing_tag(self):
		node = ParentNode(None, [LeafNode("p", "text")])
		with self.assertRaises(ValueError) as context:
			node.to_html()
		self.assertEqual(str(context.exception), "ParentNode must have a tag")

	def test_to_html_with_nested_parent_nodes(self):
		nested_node = ParentNode("url",[LeafNode("li", "Item 1"), LeafNode("li", "Item 2")])
		parent_node = ParentNode("div", [nested_node])
		self.assertEqual(parent_node.to_html(),"<div><url><li>Item 1</li><li>Item 2</li></url></div>")

	def test_to_html_missing_childrean(self):
		node = ParentNode("div", None)
		with self.assertRaises(ValueError) as context:
			node.to_html()
		self.assertEqual(str(context.exception), "ParentNode must have children")

if __name__ == "__main__":
	unittest.main()

