class HTMLNode:
	def __init__(self, tag=None, value=None, children=None, props=None):
		self.tag = tag
		self.value = value
		self.children = children
		self.props = props

	def to_html(self):
		raise NotImplementedError("to_html method not implemented yet")

	def props_to_html(self):
		if not self.props:
			return ""
		html_attrs = []
		for key, value in self.props.items():
			html_attrs.append(f' {key}="{value}"')
		return ''.join(html_attrs)

	def __repr__(self):
		return f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})"


class LeafNode(HTMLNode):
	def __init__(self, tag, value, props=None):
		super().__init__(tag, value, children=None, props=props)

	def to_html(self):
		if self.value is None:
			raise ValueError("LeafNode must have a value")
		if self.tag is None:
			return self.value
		props_str = self.props_to_html()
		return f'<{self.tag}{props_str}>{self.value}</{self.tag}>'

	def __repr__(self):
		return f"LeafNode({self.tag}, {self.value}, {self.props})"


class ParentNode(HTMLNode):
	def __init__(self, tag, children, props=None):
		super().__init__(tag=tag, value=None, children=children, props=props)

	def to_html(self):
		if self.tag is None:
			raise ValueError("ParentNode must have a tag")
		if self.children is None or len(self.children)==0:
			raise ValueError("ParentNode must have children")

		props_str = self.props_to_html()
		opening_tag = f"<{self.tag}{props_str}>"
		closing_tag = f"</{self.tag}>"
		children_html = ''.join(child.to_html() for child in self.children)
		return opening_tag + children_html + closing_tag

	def __repr__(self):
		return f"ParentNode({self.tag}, children: {self.children}, {self.props})"
