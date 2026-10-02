"""SDF parsing tests"""

import xml.etree.ElementTree as ET

from farms_core.io.sdf import Joint


def joint_xml(axis_body):
    """Revolute joint XML with the given <axis> content"""
    return ET.fromstring(f"""
    <joint name="joint" type="revolute">
      <parent>a</parent>
      <child>b</child>
      <axis><xyz>0 0 1</xyz>{axis_body}</axis>
    </joint>
    """)


def test_joint_dynamics_partial():
    """<dynamics> with only some fields: the others default to 0"""
    joint = Joint.from_xml(joint_xml(
        '<dynamics><damping>0.01</damping></dynamics>'
    ))
    assert joint.axis.dynamics == [0.01, 0.0, 0.0, 0.0]


def test_joint_dynamics_full():
    """All <dynamics> fields, in [damping, friction, reference, stiffness]"""
    joint = Joint.from_xml(joint_xml(
        '<dynamics><damping>1</damping><friction>2</friction>'
        '<spring_reference>3</spring_reference>'
        '<spring_stiffness>4</spring_stiffness></dynamics>'
    ))
    assert joint.axis.dynamics == [1.0, 2.0, 3.0, 4.0]


def test_joint_without_dynamics():
    """No <dynamics>: no dynamics"""
    assert Joint.from_xml(joint_xml('')).axis.dynamics is None
