# Coverage · release 1.0.0

Every shape of the library, the OMG pictures it follows, the sub-clause of SysML 2.0 clause 8.2.3 and the fidelity code (README, *Fidelity*). The same data as `traceability.csv`.

## Structure (53)

| Shape | kind | metaclass | OMG pictures | Sub-clause | Fidelity |
|---|---|---|---|---|---|
| package (name in tab) | `package` | Package | package-with-name-in-tab | 8.2.3.5 | = |
| package (name inside) | `package` | Package | package-with-name-inside | 8.2.3.5 | = |
| part def | `part_def` | PartDefinition | part-def | 8.2.3.11 | = |
| part def with compartments | `part_def` | PartDefinition | part-def attributes-compartment parts-compartment ports-compartment | 8.2.3.7 8.2.3.11 8.2.3.12 | = |
| part | `part` | PartUsage | part | 8.2.3.11 | = |
| part with compartments | `part` | PartUsage | part attributes-compartment parts-compartment | 8.2.3.7 8.2.3.11 | = |
| part (reference) | `part` | PartUsage | part-ref | 8.2.3.11 | = |
| attribute def | `attribute_def` | AttributeDefinition | attribute-def | 8.2.3.7 | = |
| attribute | `attribute` | AttributeUsage | attribute | 8.2.3.7 | = |
| port def | `port_def` | PortDefinition | port-def directed-features-compartment | 8.2.3.11 8.2.3.12 | = |
| port (no direction) | `port` | PortUsage | port-l-1 | 8.2.3.12 | = |
| port · left border · in | `port` | PortUsage | port-l-1 pdh-2 | 8.2.3.12 | I1 |
| port · left border · out | `port` | PortUsage | port-l-1 pdh-3 | 8.2.3.12 | I1 |
| port · left border · inout | `port` | PortUsage | port-l-1 pdh-1 | 8.2.3.12 | = |
| port · right border · in | `port` | PortUsage | port-r-1 pdh-3 | 8.2.3.12 | I1 |
| port · right border · out | `port` | PortUsage | port-r-1 pdh-2 | 8.2.3.12 | I1 |
| port · right border · inout | `port` | PortUsage | port-r-1 pdh-1 | 8.2.3.12 | = |
| port · top border · in | `port` | PortUsage | port-t-1 pdv-3 | 8.2.3.12 | I1 |
| port · top border · out | `port` | PortUsage | port-t-1 pdv-2 | 8.2.3.12 | I1 |
| port · top border · inout | `port` | PortUsage | port-t-1 pdv-1 | 8.2.3.12 | = |
| port · bottom border · in | `port` | PortUsage | port-b-1 pdv-2 | 8.2.3.12 | I1 |
| port · bottom border · out | `port` | PortUsage | port-b-1 pdv-3 | 8.2.3.12 | I1 |
| port · bottom border · inout | `port` | PortUsage | port-b-1 pdv-1 | 8.2.3.12 | = |
| port (reference, on a nested part) · dotted | `port` | PortUsage | port-l-2 pdh-2 | 8.2.3.12 | I1 |
| port (reference) · right border · dotted | `port` | PortUsage | port-r-2 pdh-2 | 8.2.3.12 | I1 |
| port (reference) · top border · dotted | `port` | PortUsage | port-t-2 pdv-3 | 8.2.3.12 | I1 |
| port (reference) · bottom border · dotted | `port` | PortUsage | port-b-2 pdv-3 | 8.2.3.12 | I1 |
| port, conjugated (~) | `port` | PortUsage | port-l-1 pdh-2 | 8.2.3.12 | I2 |
| port (large, name inside) | `port` | PortUsage | port-l-3 | 8.2.3.12 | = |
| part with ports (example) | `part` | PartUsage | part port-l-1 port-r-1 pdh-2 | 8.2.3.11 8.2.3.12 | C |
| item def | `item_def` | ItemDefinition | item-def | 8.2.3.10 | = |
| item | `item` | ItemUsage | item | 8.2.3.10 | = |
| interface def | `interface_def` | InterfaceDefinition | interface-def ends-compartment | 8.2.3.14 | = |
| connection def | `connection_def` | ConnectionDefinition | connection-def | 8.2.3.13 | = |
| enum def | `enum_def` | EnumerationDefinition | enumeration-def enums-compartment | 8.2.3.8 | = |
| comment | `comment` | Comment | comment-without-keyword | 8.2.3.4 | = |
| documentation | `doc` | Documentation | documentation-node | 8.2.3.4 | = |
| comment with keyword | `comment` | Comment | comment-with-keyword | 8.2.3.4 | = |
| package (imported) | `package` | Package | imported-package-with-name-in-tab | 8.2.3.5 | = |
| package (imported, name inside) | `package` | Package | imported-package-with-name-inside | 8.2.3.5 | = |
| variation part def | `part_def` | PartDefinition | part-def variants-compartment | 8.2.3.6 8.2.3.11 | I4 |
| attribute (reference) | `attribute` | AttributeUsage | attribute-ref | 8.2.3 (images only) | I3 |
| port (as a box) | `port` | PortUsage | port-usage | 8.2.3.12 | = |
| item (reference) | `item` | ItemUsage | item-ref | 8.2.3.10 | = |
| interface (as a box) | `interface` | InterfaceUsage | interface | 8.2.3.14 | = |
| connection (as a box) | `connection` | ConnectionUsage | connection | 8.2.3.13 | = |
| n-ary connection dot | `connection` | ConnectionUsage | n-ary-connection-dot | 8.2.3.13 | = |
| proxy (feature on a border) | `proxy` | Feature | proxy-v-1 proxy-h-1 | 8.2.3.12 | = |
| enum (usage) | `enum` | EnumerationUsage | enumeration | 8.2.3.8 | = |
| flow def | `flow_def` | FlowDefinition | flow-def | 8.2.3.16 | = |
| flow (as a box) | `flow` | FlowUsage | flow-node | 8.2.3.16 | = |
| allocation def | `allocation_def` | AllocationDefinition | allocation-def | 8.2.3.15 | = |
| allocation (as a box) | `allocation` | AllocationUsage | allocation | 8.2.3.15 | = |

## Behaviour (46)

| Shape | kind | metaclass | OMG pictures | Sub-clause | Fidelity |
|---|---|---|---|---|---|
| action def | `action_def` | ActionDefinition | action-def | 8.2.3.17 | = |
| action | `action` | ActionUsage | action | 8.2.3.17 | = |
| perform action | `perform_action` | PerformActionUsage | perform-action-usage | 8.2.3.17 | = |
| start | `start` | ActionUsage | start-node | 8.2.3.17 | = |
| done | `done` | ActionUsage | done-node | 8.2.3.17 | = |
| terminate | `terminate` | TerminateActionUsage | terminate-node | 8.2.3.17 | = |
| fork | `fork` | ForkNode | fork-node | 8.2.3.17 | = |
| join | `join` | JoinNode | join-node | 8.2.3.17 | = |
| decide | `decide` | DecisionNode | decision-node | 8.2.3.17 | = |
| merge | `merge` | MergeNode | merge-node | 8.2.3.17 | = |
| accept action | `accept` | AcceptActionUsage | accept-action-node | 8.2.3.17 | = |
| send action | `send` | SendActionUsage | send-action-node | 8.2.3.17 | = |
| state def | `state_def` | StateDefinition | state-def | 8.2.3.18 | = |
| state | `state` | StateUsage | state | 8.2.3.18 | = |
| state with actions | `state` | StateUsage | state state-actions-compartment | 8.2.3.18 | = |
| exhibit state | `exhibit_state` | ExhibitStateUsage | exhibit-state-usage | 8.2.3.18 | = |
| succession | `succession` | SuccessionAsUsage | aflow-succession | 8.2.3.17 | = |
| succession with guard | `succession` | TransitionUsage | aflow-succession | 8.2.3.17 | = |
| flow | `flow` | FlowUsage | flow | 8.2.3.16 | = |
| succession flow | `succession_flow` | SuccessionFlowUsage | succession-flow | 8.2.3.16 | = |
| transition | `transition` | TransitionUsage | transition-1 | 8.2.3.18 | = |
| action (reference) | `action` | ActionUsage | action-ref | 8.2.3.17 | = |
| parameter · left border · in | `parameter` | ReferenceUsage | param-l-1 pdh-2 | 8.2.3.12 8.2.3.17 | I1 |
| parameter · right border · out | `parameter` | ReferenceUsage | param-r-1 pdh-2 | 8.2.3.12 8.2.3.17 | I1 |
| parameter · top border · in | `parameter` | ReferenceUsage | param-t-1 pdv-3 | 8.2.3.12 8.2.3.17 | I1 |
| parameter · bottom border · out | `parameter` | ReferenceUsage | param-b-1 pdv-3 | 8.2.3.12 8.2.3.17 | I1 |
| parameter · left border · inout | `parameter` | ReferenceUsage | param-l-1 pdh-1 | 8.2.3.12 8.2.3.17 | = |
| action with parameters (example) | `action` | ActionUsage | action param-l-1 param-r-1 pdh-2 | 8.2.3.12 8.2.3.17 | C |
| assign action | `assign` | AssignmentActionUsage | assign-action-node | 8.2.3.17 | = |
| if action | `if_action` | IfActionUsage | if-else-action-node if-condition then-body else-body | 8.2.3.17 | = |
| while loop | `while_loop` | WhileLoopActionUsage | while-loop-action-node while-condition loop-body until-condition | 8.2.3.17 | = |
| for loop | `for_loop` | ForLoopActionUsage | for-loop-action-node iteration loop-body | 8.2.3.17 | = |
| swimlane | `swimlane` |  | swimlane | 8.2.3.17 | = |
| calc def | `calc_def` | CalculationDefinition | calc-def parameters-compartment result-compartment | 8.2.3.17 8.2.3.19 | = |
| calc | `calc` | CalculationUsage | calc | 8.2.3.19 | = |
| state (reference) | `state` | StateUsage | state-ref | 8.2.3.18 | = |
| entry (where the state machine starts) | `entry` | ActionUsage | entry-action-1 | 8.2.3.18 | = |
| entry action | `entry_action` | ActionUsage | entry-action-2 | 8.2.3.18 | = |
| do action | `do_action` | ActionUsage | do-action | 8.2.3.18 | = |
| exit action | `exit_action` | ActionUsage | exit-action | 8.2.3.18 | = |
| transition from a decision | `transition` | TransitionUsage | transition-2 | 8.2.3.18 | = |
| else branch | `succession` | TransitionUsage | else-branch | 8.2.3.17 | = |
| succession between states | `succession` | SuccessionAsUsage | st-succession-1 | 8.2.3.18 | = |
| succession between states (dashed) | `succession` | SuccessionAsUsage | st-succession-2 | 8.2.3.18 | = |
| binding (action parameters) | `binding` | BindingConnectorAsUsage | binding-connection | 8.2.3.13 | = |
| flow on a connection | `connect` | ConnectionUsage | flow-on-connection flow-node-r | 8.2.3.16 | D5 |

## Requirements and use cases (35)

| Shape | kind | metaclass | OMG pictures | Sub-clause | Fidelity |
|---|---|---|---|---|---|
| requirement def | `requirement_def` | RequirementDefinition | requirement-def | 8.2.3.21 | = |
| requirement def with doc | `requirement_def` | RequirementDefinition | requirement-def documentation-compartment attributes-compartment require-constraints-compartment | 8.2.3.4 8.2.3.7 8.2.3.21 | = |
| requirement | `requirement` | RequirementUsage | requirement documentation-compartment | 8.2.3.4 8.2.3.21 | = |
| constraint def | `constraint_def` | ConstraintDefinition | constraint-def | 8.2.3.20 | = |
| constraint | `constraint` | ConstraintUsage | constraint | 8.2.3.20 | = |
| constraint (reference) | `constraint` | ConstraintUsage | constraint-ref | 8.2.3.20 | = |
| use case def | `use_case_def` | UseCaseDefinition | use-case-def | 8.2.3.25 | = |
| use case | `use_case` | UseCaseUsage | use-case | 8.2.3.25 | = |
| actor | `actor` | PartUsage | actor-1 | 8.2.3.21 | = |
| subject | `subject` | ReferenceUsage | subject | 8.2.3.21 | = |
| verification def | `verification_def` | VerificationCaseDefinition | verification-def | 8.2.3.24 | = |
| verification | `verification` | VerificationCaseUsage | verification | 8.2.3.24 | = |
| satisfy | `satisfy` | SatisfyRequirementUsage | satisfy-edge | 8.2.3.21 | = |
| verify | `verify` | RequirementVerificationMembership | verify-relationship | 8.2.3.24 | = |
| include use case | `include` | IncludeUseCaseUsage | include-use-case-relationship | 8.2.3.25 | = |
| actor or subject link | `connect` |  | distinguished-parameter-link | 8.2.3.21 | = |
| requirement (reference) | `requirement` | RequirementUsage | requirement-ref | 8.2.3.21 | = |
| satisfy requirement (as a box) | `satisfy` | SatisfyRequirementUsage | satisfy-requirement-usage | 8.2.3.21 | = |
| concern def | `concern_def` | ConcernDefinition | concern-def | 8.2.3.21 | = |
| concern | `concern` | ConcernUsage | concern | 8.2.3.21 | = |
| stakeholder | `stakeholder` | PartUsage | stakeholder | 8.2.3.21 | = |
| frame concern | `frame_concern` | ConcernUsage | frame-concern-node | 8.2.3.21 | = |
| assume constraint | `assume_constraint` | ConstraintUsage | assume-constraint-node | 8.2.3.20 | = |
| require constraint | `require_constraint` | ConstraintUsage | require-constraint-node | 8.2.3.21 | = |
| assert constraint | `assert_constraint` | AssertConstraintUsage | assert-constraint-node | 8.2.3.20 | = |
| verify requirement | `verify_requirement` | RequirementUsage | verify-requirement-node | 8.2.3.24 | = |
| analysis def | `analysis_def` | AnalysisCaseDefinition | analysis-def objective-compartment | 8.2.3.22 8.2.3.23 | = |
| analysis | `analysis` | AnalysisCaseUsage | analysis | 8.2.3.23 | = |
| include use case (as a box) | `include` | IncludeUseCaseUsage | include-use-case-usage | 8.2.3.25 | = |
| actor (as a box) | `actor` | PartUsage | actor-2 | 8.2.3.21 | = |
| frame | `frame` | FramedConcernMembership | frame-relationship frame-edge | 8.2.3.21 | = |
| assume | `assume` | RequirementConstraintMembership | assume-edge | 8.2.3.20 | = |
| require | `require` | RequirementConstraintMembership | require-edge | 8.2.3.21 | = |
| assert | `assert` | AssertConstraintUsage | assert-edge | 8.2.3.20 | = |
| concern–stakeholder link | `stakeholder_link` | StakeholderMembership | concern-stakeholder-link | 8.2.3.21 | = |

## Relationships (26)

| Shape | kind | metaclass | OMG pictures | Sub-clause | Fidelity |
|---|---|---|---|---|---|
| subclassification (specializes) | `specialization` | Subclassification | subclassification | 8.2.3.6 | = |
| defined by (feature typing) ≈ | `typing` | FeatureTyping | definition | 8.2.3.6 | D1 |
| subsetting | `subsetting` | Subsetting | subsetting | 8.2.3.6 | = |
| reference subsetting ≈ | `reference_subsetting` | ReferenceSubsetting | reference-subsetting | 8.2.3.6 | D1 |
| redefinition ≈ | `redefinition` | Redefinition | redefinition | 8.2.3.6 | D1 |
| composite membership (owner → part) | `composition` | FeatureMembership | composite-feature-membership | 8.2.3.6 | = |
| reference membership (owner → ref) | `reference` | FeatureMembership | noncomposite-feature-membership | 8.2.3.6 | = |
| owned membership (namespace → member) | `membership` | OwningMembership | owned-membership | 8.2.3.5 | = |
| import | `import` | MembershipImport | import | 8.2.3.5 | = |
| dependency | `dependency` | Dependency | binary-dependency | 8.2.3.3 | = |
| connection | `connect` | ConnectionUsage | connection-graphical-1 | 8.2.3.13 | = |
| interface | `interface` | InterfaceUsage | interface-connection | 8.2.3.14 | = |
| binding | `binding` | BindingConnectorAsUsage | binding-connection | 8.2.3.13 | = |
| flow | `flow` | FlowUsage | flow | 8.2.3.16 | = |
| allocate | `allocate` | AllocationUsage | allocate-relationship | 8.2.3.15 | = |
| perform | `perform` | PerformActionUsage | perform-edge | 8.2.3.17 | = |
| exhibit | `exhibit` | ExhibitStateUsage | exhibit-edge | 8.2.3.18 | = |
| annotation (comment link) | `annotation` | Annotation | annotation-link | 8.2.3.4 | = |
| unowned membership (namespace → member) | `membership` | Membership | unowned-membership | 8.2.3.5 | = |
| import all members (::*) | `import` | NamespaceImport | top-level-import | 8.2.3.5 | = |
| import recursively (::**) | `import` | MembershipImport | recursive-import | 8.2.3.5 | = |
| n-ary dependency dot | `dependency` | Dependency | n-ary-association-dot | 8.2.3.3 | = |
| n-ary dependency · client link | `dependency_client` | Dependency | n-ary-dependency-client-link | 8.2.3.3 | = |
| n-ary dependency · supplier link | `dependency_supplier` | Dependency | n-ary-dependency-supplier-link | 8.2.3.3 | = |
| connection def (as a line) | `connection_def` | ConnectionDefinition | connection-def-graphical-1 | 8.2.3.13 | = |
| connection def (as a line, directed) | `connection_def` | ConnectionDefinition | connection-def-graphical-2 | 8.2.3.13 | = |

## Occurrences and interactions (15)

| Shape | kind | metaclass | OMG pictures | Sub-clause | Fidelity |
|---|---|---|---|---|---|
| occurrence def | `occurrence_def` | OccurrenceDefinition | occurrence-def | 8.2.3.9 | = |
| occurrence | `occurrence` | OccurrenceUsage | occurrence | 8.2.3.9 | = |
| occurrence (reference) | `occurrence` | OccurrenceUsage | occurrence-ref | 8.2.3.9 | = |
| individual def | `individual_def` | OccurrenceDefinition | occurrence-def | 8.2.3.9 | I4 |
| snapshot | `snapshot` | OccurrenceUsage | snapshot | 8.2.3.9 | = |
| timeslice | `timeslice` | OccurrenceUsage | timeslice | 8.2.3.9 | = |
| event occurrence def | `event_occurrence_def` | OccurrenceDefinition | event-occurrence-def | 8.2.3.9 | = |
| event occurrence | `event_occurrence` | EventOccurrenceUsage | event-occurrence | 8.2.3.9 | = |
| portion (occurrence ◖— snapshot/timeslice) ≈ | `portion` | OccurrenceUsage | portion-relationship | 8.2.3.9 | D4 |
| lifeline | `part` | PartUsage | sq-part lifeline | 8.2.3.9 | = |
| event on a lifeline | `event_occurrence` | EventOccurrenceUsage | sq-ev-occurrence-label | 8.2.3 (images only) | I3 |
| message | `message` | FlowUsage | message | 8.2.3.16 | = |
| event (occurrence → event) | `event` | EventOccurrenceUsage | event-edge | 8.2.3.9 | = |
| succession (sequence) | `succession` | SuccessionAsUsage | sq-succession | 8.2.3.9 | = |
| message on a connection | `connect` | ConnectionUsage | flow-on-connection message-node-r | 8.2.3.16 | D5 |

## Views and metadata (14)

| Shape | kind | metaclass | OMG pictures | Sub-clause | Fidelity |
|---|---|---|---|---|---|
| view frame | `view` | ViewUsage | framed-view | 8.2.3.26 | = |
| view frame with info compartments | `view` | ViewUsage | framed-view view-frame-info-compartment-bl view-frame-info-compartment-br | 8.2.3.26 | = |
| view def | `view_def` | ViewDefinition | view-def | 8.2.3.26 | = |
| view | `view` | ViewUsage | view | 8.2.3.26 | = |
| viewpoint def | `viewpoint_def` | ViewpointDefinition | viewpoint-def | 8.2.3.26 | = |
| viewpoint | `viewpoint` | ViewpointUsage | viewpoint | 8.2.3.26 | = |
| expose | `expose` | MembershipExpose | expose-r | 8.2.3.26 | = |
| expose all members (::*) | `expose` | NamespaceExpose | toplevel-expose-r | 8.2.3.26 | = |
| expose recursively (::**) | `expose` | MembershipExpose | recursive-expose-r | 8.2.3.26 | = |
| metadata def | `metadata_def` | MetadataDefinition | metadata-def | 8.2.3.27 | = |
| metadata (on an element) | `metadata` | MetadataUsage | metadata-feature-annotation-node | 8.2.3.27 | = |
| def with a user keyword (#) | `extended_def` | Definition | extended-def | 8.2.3.6 | = |
| usage with a user keyword (#) | `extended_usage` | Usage | extended-usage | 8.2.3.6 | = |
| textual representation | `rep` | TextualRepresentation | textual-representation-node | 8.2.3.4 | = |

## Starter templates (8)

| Shape | kind | metaclass | OMG pictures | Sub-clause | Fidelity |
|---|---|---|---|---|---|
| template · part decomposition | `part_def` | PartDefinition | part-def part composite-feature-membership | 8.2.3.6 8.2.3.11 | C |
| template · interconnection (parts, ports, flow) | `part` | PartUsage | part port-l-1 port-r-1 pdh-2 connection-graphical-1 flow-on-connection flow-node-r | 8.2.3.11 8.2.3.12 8.2.3.13 8.2.3.16 | C |
| template · action flow | `start` | ActionUsage | start-node action decision-node merge-node done-node aflow-succession else-branch | 8.2.3.17 | C |
| template · state machine | `state_def` | StateDefinition | state-def state start-node st-succession-1 transition-1 state-actions-compartment | 8.2.3.17 8.2.3.18 | C |
| template · requirement with satisfy and verify | `requirement` | RequirementUsage | requirement documentation-compartment part verification satisfy-edge verify-relationship | 8.2.3.4 8.2.3.11 8.2.3.21 8.2.3.24 | C |
| template · use cases | `actor` | PartUsage | actor-1 use-case subject distinguished-parameter-link include-use-case-relationship | 8.2.3.21 8.2.3.25 | C |
| template · sequence (messages between lifelines) | `part` | PartUsage | sq-part lifeline message | 8.2.3.9 8.2.3.16 | C |
| template · packages with import | `package` | Package | package-with-name-in-tab part-def action-def import | 8.2.3.5 8.2.3.11 8.2.3.17 | C |
