import math
from functools import cached_property

from ...solution import Solution as _Solution


class Node:
    """Node.

    Args:
        id (str): Id of node.
    """

    def __init__(self, id: str) -> None:
        self.visited = False
        self.id = id
        self.neighbors: list[Node] = []

    @property
    def degree(self) -> int:
        """
        Returns:
            int: Returns the degree of the node (number of edges).
        """
        return len(self.neighbors)

    def is_corner(self) -> bool:
        """
        Returns:
            bool: Returns whether the node is a corner (degree is 2).
        """
        return self.degree == 2

    def is_edge(self) -> bool:
        """
        Returns:
            bool: Returns whether the node is on the edge of the grid
              (degree 2 or 3); includes corners.
        """
        return self.degree <= 3

    def is_interior(self) -> bool:
        """
        Returns:
            bool: Returns whether the node is an inner node of the grid
              (degree >=4).
        """
        return self.degree >= 4

    def set_neighbors(self, nodes: list['Node']) -> None:
        """Assigns `nodes` as the neighbors of the node. Existing neighbors
        are overridden.

        Args:
            nodes (list[Node]): Neighbor nodes.
        """
        self.neighbors = nodes

    def add_neighbor(self, node: 'Node', *nodes: 'Node') -> None:
        """Add `node` as neighbor.

        Args:
            node (Node): Node to add as neighbor.
        """
        for node_ in [node, *nodes]:
            self.neighbors.append(node_)

    def has_neighbor(self, node_id: str) -> bool:
        """Checks whether the node has a neighbor node `node_id`.

        Args:
            node_id (str): Id of neighbor node.

        Returns:
            bool: Returns if the node is a neighbor of this node.
        """
        return Node(node_id) in self.neighbors

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Node):
            return NotImplemented
        return other.id == self.id

    def __str__(self) -> str:
        return self.id
        # return (
        #     f'Node(id={self.id}, degree={self.degree}, '
        #     f'neighbors={[node.id for node in self.neighbors]})'
        # )

    def __repr__(self) -> str:
        return self.__str__()


class NodeGrid:
    """Grid of nodes.

    Assumptions:
        1. The grid is a square (width and height are equal).
        2. There is exactly one center node (width and height are uneven).
    """

    def __init__(self, nodes: dict[str, Node]) -> None:
        self.nodes = nodes

    @cached_property
    def corners(self) -> list[Node]:
        """
        Returns:
            list[Node]: Returns the corners of the grid (nodes with degree 2).
        """
        return [node for node in self.nodes.values() if node.is_corner()]

    @cached_property
    def width(self) -> int:
        """
        Returns:
            int: Returns the width of the grid.
        """
        width = int(math.sqrt(len(self.nodes)))
        assert width % 2 == 1, f'Expected width to be uneven but got {width}.'
        return width

    def find_center(self) -> Node:
        """Finds the center of the grid.

        Raises:
            RuntimeError: Raised if no unique solution was found.

        Returns:
            Node: Reuturns the center node.
        """
        half_width = self.width // 2
        corners = self.corners
        assert len(corners) == 4

        # walk halfway to other corner
        solutions: set[str] = set()
        for corner in corners:
            start_node = corner
            inter_node, distance = self.walk_along_edge(
                start_node,
                limit=half_width,
            )
            assert distance == half_width

            # walk half of width to get to center
            node, distance = self.walk_straight(inter_node, limit=half_width)
            assert distance == half_width

            solutions.add(node.id)

        if len(solutions) > 1:
            raise RuntimeError('Could not find a unique solution.')

        return node

    def walk_along_edge(
        self,
        start_node: Node,
        *,
        limit: int = 0,
    ) -> tuple[Node, int]:
        """Walk from a `start_node` along the edge to a corner or a maximum
        of `distance` steps. The `start_node` must be an edge node.

        Args:
            start_node (Node): Start node. Must be an edge node.
            limit (int): Maximum distance to walk. Defaults to 0.

        Returns:
            tuple[Node, int]: Returns the corner and the distance walked.
        """
        if not start_node.is_edge():
            raise ValueError(f'Start node must be an edge got {start_node}.')

        limit = limit or 2**16
        distance = 0
        visited: set[str] = set()
        current_node = start_node

        while (
            not current_node.is_corner() or current_node == start_node
        ) and distance < limit:
            visited.add(current_node.id)

            for neighbor in current_node.neighbors:
                if neighbor.is_edge() and neighbor.id not in visited:
                    current_node = neighbor
                    break
            else:
                raise RuntimeError(
                    f'Could not walk further from {current_node}.'
                )

            distance += 1

        return current_node, distance

    def walk_straight(
        self,
        start_node: Node,
        *,
        limit: int = 0,
    ) -> tuple[Node, int]:
        """Walk straight from one side to the opposite side. `start_node`
        must be an edge and not a corner. From the starting node, we use
        the neighbor edges to narrow the direction. The next node must always
        share two neighbors with the side nodes.

        Args:
            start_node (Node): Starting node.
            limit (int, optional): Maximum distance to walk. If 0, then we
              walk until we hit the edge again. Defaults to 0.

        Raises:
            ValueError: Raised if the start_node is invalid.

        Returns:
            tuple[Node, int]: Returns the last node and the distance walked.
        """

        if not start_node.is_edge() or start_node.is_corner():
            raise ValueError(
                f'Start node must be an edge and not a corner got '
                f'{start_node}. Use `walk_along_edge` instead.'
            )

        limit = limit or 2**16
        distance = 0
        visited: set[str] = set()
        current_node = start_node

        side_nodes: list[Node] = [
            node for node in current_node.neighbors if node.is_edge()
        ]

        while (
            not current_node.is_edge() or current_node == start_node
        ) and distance < limit:
            visited.add(current_node.id)

            neighbor_candidates = [
                neighbor
                for side_node in side_nodes
                for neighbor in side_node.neighbors
                if neighbor.id not in visited and not neighbor.is_corner()
            ]

            for neighbor in current_node.neighbors:
                if not neighbor.is_interior() or neighbor.id in visited:
                    continue

                neighbor_side_nodes = [
                    candidate
                    for candidate in neighbor_candidates
                    if candidate.has_neighbor(neighbor.id)
                ]

                if len(neighbor_side_nodes) < 2:
                    continue

                visited |= {side_node.id for side_node in side_nodes}
                current_node = neighbor
                side_nodes = neighbor_side_nodes

            distance += 1

        return current_node, distance

    @classmethod
    def create(cls, instructions: list[str]) -> 'NodeGrid':
        """Creates a grid of nodes.

        Args:
            instructions (list[str]): List of instructions in the form of
              node-edge_1,edge_2, ..., e.g., 6-9,8.

        Returns:
            NodeGrid: Returns a mapping of node_id to instance.
        """

        nodes: dict[str, Node] = {}
        for instr in instructions:
            node_id, edges = instr.split('-')
            edges = edges.split(',')

            node = nodes.get(node_id, Node(node_id))
            nodes[node_id] = node

            for edge in edges:
                if edge not in nodes:
                    nodes[edge] = Node(edge)

                neighbor = nodes[edge]

                # bidirectional edge
                node.add_neighbor(neighbor)
                neighbor.add_neighbor(node)

        return NodeGrid(nodes)


class Solution(_Solution[list[str], str]):
    def __init__(self, session_cookie: str) -> None:
        super().__init__(
            day=6,
            session_cookie=session_cookie,
        )

    def part_1(self, inputs: list[str]) -> str:

        grid = NodeGrid.create(inputs)
        center = grid.find_center()

        return center.id

    def part_2(self, inputs: list[str]) -> str:

        return 0
