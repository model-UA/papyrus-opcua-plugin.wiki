# OPC UA to UML Transformation

In this representation transformation a OPC UA NodeSet model is read and iterated over all entries. This produces overhead as probably not all elements will change when the NodeSet file was changed, but the plugin cannot detect which elements have changed. 

Transformation is done in the following order:
1. [Namespaces](#namespaces)
2. [AliasTable](#aliastable)
3. [Delete removed elements](#delete-removed-elements)
4. [UATypes](#uatypes)
5. [UAInstances](#uainstances)
6. [References between ReferencesTypes](#references-between-referencesTypes)
7. [Remaining References](#remaining-references)
8. [Set UML References to Elements](#set-uml-references-to-elements)
9. [Transform Role Permissions](#transform-role-rermissions)
10. [Transform DataTypeDefinitions](#transform-datatypedefinitions) 

## Namespaces

## AliasTable

## Delete removed elements

## UATypes

## UAInstances

## References between ReferencesTypes

## Remaining References

## Set UML References to Elements

## Transform Role Permissions

## Transform DataTypeDefinitions 
