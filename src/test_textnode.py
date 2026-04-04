import unittest

from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import LeafNode

class TestTextNode(unittest.TestCase):
	def test_eq(self):
		node = TextNode("This is a text node", TextType.BOLD)
		node2 = TextNode("This is a text node", TextType.BOLD)
		self.assertEqual(node, node2)

	def test_eq_different_text(self):
		node = TextNode("Text1", TextType.TEXT)
		node2 = TextNode("Text2", TextType.TEXT)
		self.assertNotEqual(node, node2)

	def test_eq_different_type(self):
		node = TextNode("Text", TextType.TEXT)
		node2 = TextNode("Text", TextType.BOLD)
		self.assertNotEqual(node, node2)

	def test_eq_different_url(self):
		node = TextNode("Text", TextType.LINK, "https://example.com")
		node2 = TextNode("Text", TextType.LINK)
		self.assertNotEqual(node, node2)

	def test_repr(self):
		node = TextNode("This is a text node", TextType.TEXT, "https://www.boot.dev")
		self.assertEqual(
			"TextNode(This is a text node, text, https://www.boot.dev)", repr(node)
		)
	def test_eq_url(self):
		node = TextNode("This is a text node", TextType.TEXT, "https://www.boot.dev")
		node2 = TextNode("This is a text node", TextType.TEXT, "https://www.boot.dev")
		self.assertEqual(node, node2)

class TestTextNodeToHtmlNode(unittest.TestCase):
	def test_text(self):
		node = TextNode("This is a text node", TextType.TEXT)
		html_node = text_node_to_html_node(node)
		self.assertEqual(html_node.tag, None)
		self.assertEqual(html_node.value, "This is a text node")
		self.assertIsNone(html_node.props)
		self.assertEqual(str(html_node), "LeafNode(None, This is a text node, None)")

	def test_bold(self):
		node = TextNode("Bold text", TextType.BOLD)
		html_node = text_node_to_html_node(node)
		self.assertEqual(html_node.tag, "b")
		self.assertEqual(html_node.value, "Bold text")
		self.assertIsNone(html_node.props)
		self.assertEqual(str(html_node), "LeafNode(b, Bold text, None)")

	def test_italic(self):
		node = TextNode("Italic text", TextType.ITALIC)
		html_node = text_node_to_html_node(node)
		self.assertEqual(html_node.tag, "i")
		self.assertEqual(html_node.value, "Italic text")
		self.assertIsNone(html_node.props)
		self.assertEqual(str(html_node), "LeafNode(i, Italic text, None)")

	def test_code(self):
		node = TextNode("Code text", TextType.CODE)
		html_node = text_node_to_html_node(node)
		self.assertEqual(html_node.tag, "code")
		self.assertEqual(html_node.value, "Code text")
		self.assertIsNone(html_node.props)
		self.assertEqual(str(html_node), "LeafNode(code, Code text, None)")

	def test_link(self):
		node = TextNode("Link text", TextType.LINK, "https://www.example.com")
		html_node = text_node_to_html_node(node)
		self.assertEqual(html_node.tag, "a")
		self.assertEqual(html_node.value, "Link text")
		self.assertEqual(html_node.props, {"href": "https://www.example.com"})
		self.assertEqual(str(html_node), 'LeafNode(a, Link text, {\'href\': \'https://www.example.com\'})')

	def test_image(self):
		node = TextNode("Alt text", TextType.IMAGE, "https://www.example.com/image.jpg")
		html_node = text_node_to_html_node(node)
		self.assertEqual(html_node.tag, "img")
		self.assertEqual(html_node.value, "")
		self.assertEqual(html_node.props, {"src": "https://www.example.com/image.jpg","alt": "Alt text"})
		self.assertEqual(str(html_node), 'LeafNode(img, , {\'src\': \'https://www.example.com/image.jpg\', \'alt\': \'Alt text\'})')

	def test_invalid_type(self):
		node = TextNode("Invalid", TextType.TEXT)
		node.text_type = "INVALID_TYPE"
		with self.assertRaises(ValueError) as content:
			text_node_to_html_node(node)
		self.assertEqual(str(content.exception), "Unknown text type: INVALID_TYPE")

if __name__ == "__main__":
	unittest.main()

