# Server hasMetadata Metadata
disjoint: `Server DisjointWith Metadata`

existential: `Server SubClassOf hasMetadata some Metadata`

global range: `owl:Thing SubClassOf hasMetadata only Metadata`

inverse scoped functionality: `Metadata SubClassOf inverse hasMetadata max 1 owl:Thing`

qualified scoped functionality: `Server SubClassOf hasMetadata max 1 Metadata`

# Metadata hasFormat Format
disjoint: `Metadata DisjointWith Format`

existential: `Metadata SubClassOf hasFormat some Format`

global domain: `hasFormat some owl:Thing SubClassOf Metadata`

global range: `owl:Thing SubClassOf hasFormat only Format`

qualified scoped functionality: `Metadata SubClassOf hasFormat max 1 Format`

# Metadata hasLocation Location
disjoint: `Metadata DisjointWith Location`

global domain: `hasLocation some owl:Thing SubClassOf Metadata`

global range: `owl:Thing SubClassOf hasLocation only Location`

inverse existential: `Location SubClassOf inverse hasLocation some Metadata`

qualified scoped functionality: `Metadata SubClassOf hasLocation max 1 Location`

# Server hasTool Tool
disjoint: `Server DisjointWith Tool`

existential: `Server SubClassOf hasTool some Tool`

global domain: `hasTool some owl:Thing SubClassOf Server`

global range: `owl:Thing SubClassOf hasTool only Tool`

inverse existential: `Tool SubClassOf inverse hasTool some Server`

inverse qualified scoped functionality: `Tool SubClassOf inverse hasTool max 1 Server`

# Tool hasParameter Parameter
disjoint: `Tool DisjointWith Parameter`

global domain: `hasParameter some owl:Thing SubClassOf Tool`

global range: `owl:Thing SubClassOf hasParameter only Parameter`

inverse existential: `Parameter SubClassOf inverse hasParameter some Tool`

inverse qualified scoped functionality: `Parameter SubClassOf inverse hasParameter max 1 Tool`

# Parameter isOfDataType DataType
disjoint: `Parameter DisjointWith DataType`

existential: `Parameter SubClassOf isOfDataType some DataType`

global range: `owl:Thing SubClassOf isOfDataType only DataType`

qualified scoped functionality: `Parameter SubClassOf isOfDataType max 1 DataType`

# Parameter containsElement Element
disjoint: `Parameter DisjointWith Element`

global range: `owl:Thing SubClassOf containsElement only Element`

# Element isOfDataType DataType
disjoint: `Element DisjointWith DataType`

existential: `Element SubClassOf isOfDataType some DataType`

global range: `owl:Thing SubClassOf isOfDataType only DataType`

qualified scoped functionality: `Element SubClassOf isOfDataType max 1 DataType`

# Parameter hasMetadata Metadata
disjoint: `Parameter DisjointWith Metadata`

existential: `Parameter SubClassOf hasMetadata some Metadata`

global range: `owl:Thing SubClassOf hasMetadata only Metadata`

inverse scoped functionality: `Metadata SubClassOf inverse hasMetadata max 1 owl:Thing`

qualified scoped functionality: `Parameter SubClassOf hasMetadata max 1 Metadata`

# Tool hasMetadata Metadata
disjoint: `Tool DisjointWith Metadata`

existential: `Tool SubClassOf hasMetadata some Metadata`

global range: `owl:Thing SubClassOf hasMetadata only Metadata`

inverse scoped functionality: `Metadata SubClassOf inverse hasMetadata max 1 owl:Thing`

qualified scoped functionality: `Tool SubClassOf hasMetadata max 1 Metadata`

# Parameter hasRequirementStatus RequirementStatus
disjoint: `Parameter DisjointWith RequirementStatus`

existential: `Parameter SubClassOf hasRequirementStatus some RequirementStatus`

global domain: `hasRequirementStatus some owl:Thing SubClassOf Parameter`

global range: `owl:Thing SubClassOf hasRequirementStatus only RequirementStatus`

inverse existential: `RequirementStatus SubClassOf inverse hasRequirementStatus some Parameter`

qualified scoped functionality: `Parameter SubClassOf hasRequirementStatus max 1 RequirementStatus`

# Element hasMetadata Metadata
disjoint: `Element DisjointWith Metadata`

existential: `Element SubClassOf hasMetadata some Metadata`

global range: `owl:Thing SubClassOf hasMetadata only Metadata`

inverse scoped functionality: `Metadata SubClassOf inverse hasMetadata max 1 owl:Thing`

qualified scoped functionality: `Element SubClassOf hasMetadata max 1 Metadata`

# Tool hasFailureMode FailureMode
disjoint: `Tool DisjointWith FailureMode`

existential: `Tool SubClassOf hasFailureMode some FailureMode`

global domain: `hasFailureMode some owl:Thing SubClassOf Tool`

global range: `owl:Thing SubClassOf hasFailureMode only FailureMode`

inverse existential: `FailureMode SubClassOf inverse hasFailureMode some Tool`

# Tool hasGoal Goal
disjoint: `Tool DisjointWith Goal`

existential: `Tool SubClassOf hasGoal some Goal`

global domain: `hasGoal some owl:Thing SubClassOf Tool`

global range: `owl:Thing SubClassOf hasGoal only Goal`

inverse existential: `Goal SubClassOf inverse hasGoal some Tool`

qualified scoped functionality: `Tool SubClassOf hasGoal max 1 Goal`

# Tool triggers StateTransition
disjoint: `Tool DisjointWith StateTransition`

global domain: `triggers some owl:Thing SubClassOf Tool`

global range: `owl:Thing SubClassOf triggers only StateTransition`

inverse existential: `StateTransition SubClassOf inverse triggers some Tool`

# Goal involves StateTransition
disjoint: `Goal DisjointWith StateTransition`

global domain: `involves some owl:Thing SubClassOf Goal`

global range: `owl:Thing SubClassOf involves only StateTransition`

inverse existential: `StateTransition SubClassOf inverse involves some Goal`

# Goal isDefinedAs Definition
disjoint: `Goal DisjointWith Definition`

existential: `Goal SubClassOf isDefinedAs some Definition`

global domain: `isDefinedAs some owl:Thing SubClassOf Goal`

global range: `owl:Thing SubClassOf isDefinedAs only Definition`

inverse existential: `Definition SubClassOf inverse isDefinedAs some Goal`

inverse qualified scoped functionality: `Definition SubClassOf inverse isDefinedAs max 1 Goal`

qualified scoped functionality: `Goal SubClassOf isDefinedAs max 1 Definition`

# Metadata hasName xsd:string
existential: `Metadata SubClassOf hasName some xsd:string`

global domain: `hasName some owl:Thing SubClassOf Metadata`

global range: `owl:Thing SubClassOf hasName only xsd:string`

qualified scoped functionality: `Metadata SubClassOf hasName max 1 xsd:string`

# FailureMode hasContingencyPlan xsd:string
existential: `FailureMode SubClassOf hasContingencyPlan some xsd:string`

global domain: `hasContingencyPlan some owl:Thing SubClassOf FailureMode`

global range: `owl:Thing SubClassOf hasContingencyPlan only xsd:string`

qualified scoped functionality: `FailureMode SubClassOf hasContingencyPlan max 1 xsd:string`

# Definition definitionAsString xsd:string
existential: `Definition SubClassOf definitionAsString some xsd:string`

global range: `owl:Thing SubClassOf definitionAsString only xsd:string`

qualified scoped functionality: `Definition SubClassOf definitionAsString max 1 xsd:string`

# Metadata hasDescription xsd:string
global domain: `hasDescription some owl:Thing SubClassOf Metadata`

global range: `owl:Thing SubClassOf hasDescription only xsd:string`

qualified scoped functionality: `Metadata SubClassOf hasDescription max 1 xsd:string`

# Metadata hasTag xsd:string
global domain: `hasTag some owl:Thing SubClassOf Metadata`

global range: `owl:Thing SubClassOf hasTag only xsd:string`

# Location locationAsString xsd:string
global range: `owl:Thing SubClassOf locationAsString only xsd:string`

qualified scoped functionality: `Location SubClassOf locationAsString max 1 xsd:string`

# Location hasURI xsd:anyURI
global range: `owl:Thing SubClassOf hasURI only xsd:anyURI`

qualified scoped functionality: `Location SubClassOf hasURI max 1 xsd:anyURI`

# Location hasIP xsd:anyURI
global range: `owl:Thing SubClassOf hasIP only xsd:anyURI`

qualified scoped functionality: `Location SubClassOf hasIP max 1 xsd:anyURI`

# Location hasFilePath xsd:string
global range: `owl:Thing SubClassOf hasFilePath only xsd:string`

qualified scoped functionality: `Location SubClassOf hasFilePath max 1 xsd:string`

# Element containsElement Element
global range: `owl:Thing SubClassOf containsElement only Element`

# Input SubClassOf Parameter
subclass: `Input SubClassOf Parameter`

# Output SubClassOf Parameter
subclass: `Output SubClassOf Parameter`

# Inout SubClassOf Parameter
subclass: `Inout SubClassOf Parameter`

# Retrieval SubClassOf Goal
subclass: `Retrieval SubClassOf Goal`

# Search SubClassOf Retrieval
subclass: `Search SubClassOf Retrieval`

# Acquisition SubClassOf Retrieval
subclass: `Acquisition SubClassOf Retrieval`

# Analysis subClassOf Goal
subclass: `Analysis SubClassOf Goal`

# Filtering SubClassOf Analysis
subclass: `Filtering SubClassOf Analysis`

# Sorting SubClassOf Analysis
subclass: `Sorting SubClassOf Analysis`

# Rank SubClassOf Sorting
subclass: `Rank SubClassOf Sorting`

# Alphanumeric SubClassOf Sorting
subclass: `Alphanumeric SubClassOf Sorting`

# Numeric SubClassOf Sorting
subclass: `Numeric SubClassOf Sorting`

# Alphabetic SubClassOf Sorting
subclass: `Alphabetic SubClassOf Sorting`

# Examination SubClassOf Analysis
subclass: `Examination SubClassOf Analysis`

# Verification SubClassOf Examination
subclass: `Verification SubClassOf Examination`

# Comparison SubClassOf Examination
subclass: `Comparison SubClassOf Examination`

# Transformation SubClassOf Goal
subclass: `Transformation SubClassOf Goal`

# Calculation SubClassOf Transformation
subclass: `Calculation SubClassOf Transformation`

# Conversion SubClassOf Transformation
subclass: `Conversion SubClassOf Transformation`

# Value SubClassOf Conversion
subclass: `Value SubClassOf Conversion`

# Representation SubClassOf Conversion
subclass: `Representation SubClassOf Conversion`

# Update SubClassOf Transformation
subclass: `Update SubClassOf Transformation`

# Additon SubClassOf Update
subclass: `Additon SubClassOf Update`

# Modification SubClassOf Update
subclass: `Modification SubClassOf Update`

# Removal SubClassOf Update
subclass: `Removal SubClassOf Update`

# Deletion SubClassOf Removal
subclass: `Deletion SubClassOf Removal`

# Clearing SubClassOf Removal
subclass: `Clearing SubClassOf Removal`

# Generation SubClassOf Goal
subclass: `Generation SubClassOf Goal`

# Execution SubClassOf Goal
subclass: `Execution SubClassOf Goal`

# Inaction SubClassOf Goal
subclass: `Inaction SubClassOf Goal`

# Simulation SubClassOf Goal
subclass: `Simulation SubClassOf Goal`

