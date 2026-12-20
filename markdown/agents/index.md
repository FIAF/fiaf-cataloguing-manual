
An Agent can be a Person, a Corporate body, a Collective agent, or a Family.[^1] 

Record the Agent(s) and their function in the terms and language in which they appear, either in the sources of information or in the language of the institution, or both.[^2] 

Optionally, if the Agent is credited under a name that is not identical with the preferred name from an authority file, record the name as used in the current instance of the related entity. 
Some databases may include fields and structures to deal with various alternative or credited forms of the Agent name. These may vary from institution to institution according to the types of moving image material held. 

Because responsibility for moving image materials is most often complex and highly diverse, institutions - particularly those with special interests - should determine the number of Agents and the types of roles and activities they wish to include, e.g. the total of all cast and credits of a Work.

| **Work** | **Variant** | **Manifestation** | **Item** |
| --- | --- | --- | --- |
| Cast | Dubbing cast | Distributor/Publisher | Acquisition source (e.g. donor) |
| Cinematographer/ Director of photography | Additional credits | Broadcaster | Curator |
| Presenter | Additional cast | Streaming Channel | Lab technician |
| Director |  | Manufacturer | Archivist |
| Producer |  |  |  |
| Production Company |  |  |  |

**Authority Records**

In many relational databases Agents have their own actual records with their own identifier fields such as reference numbers, activities, nationality, etc. In these cases, relevant name/agent fields within Works, Variants, Manifestations, and Items will link through to these Agent records.

Agent records should contain additional important metadata to aid disambiguation and correct identification. It is important to have such other identification factors relating to any Agent records in order for clarity, especially where there are different people/organisations with identical or very similar names.
An Agent record should always include the following core information:

-  the main preferred form of name
-  reference or links to any alternative names, credited names, or pseudonyms used
-  the activity/activities of the Agent

And ideally, also include the following, as applicable and if known:

-  date of birth
-  place & country of birth
-  date of death
-  place & country of death
-  nationality
-  VIAF or other international name identifier


<br><center><object data="/diagrams/Agents2.drawio.svg" type="image/svg+xml" width="75%"></object></center>  

As with establishing [country of reference for a moving image work](../works/elements_of_a_work_variant/index.md#sec-country_of_reference), place/country/nationality may be impacted by historical geopolitical considerations, e.g. those Agents who were born and died in areas of what was previously northern India before partition, but which are now in Pakistan or Bangladesh. 

In database systems where place and country of birth/death are together in one field and taken from controlled lists of terms that default to the most recent corresponding country, then qualifying notes should ideally be added for clarity, for example:

!!! example "Example"
              
    Main preferred name: Wolfgang Kirchner  
    Activity: Director; Scriptwriter  
    Born: 1935    
    Birth place/country: Gdansk, Poland  
    Note: Was born in Danzig (which later became Gdansk), when it was a part of Germany.  
    Nationality: German; West German

Cultural and self-identity aspects relating to the individual should also be considered with nationality. 

It is for institutions to decide whether to use nationalities that are sub-divisions of ISO codes that relate to regions too (some of which may reflect former countries historically), e.g. Scottish, Welsh, Québécois, etc. This would mean assigning two nationalities in such instances, e.g. that an Agent is both British and Welsh; Canadian and Québécois, etc. 

In the same way, an Agent whose life and moving image works spanned across changes of country/nationality can be given two nationalities, e.g. German and West German.

Institutions should also consider relevant national or international legislation relating to holding personal data in making decisions about what data to capture, e.g. General Data Protection Regulation (GDPR), Personal Data Protection Acts (PDPA), etc.


**Agent Relationships**

Agent records may be related/linked to other Agent records

<br><center><object data="/diagrams/Agents1.drawio.svg" type="image/svg+xml" width="75%"></object></center>  


For example:


<center><object data="/images/Screenshot_agentrecordeg1.png" width="75%"></object></center>



<center><object data="/images/Screenshot_agentrecordeg4.png" width="75%"></object></center>




<center><object data="/images/Screenshot_agentrecordeg3.png" width="75%"></object></center>


Or else, additional identifying metadata can be added to a biographical or notes field, e.g.

<center><object data="/images/Screenshot_agentrecordeg2.png" width="100%"></object></center>


A relationship captured between people and/or organisation records can also act as an identifier itself.

Having these identification factors are important for both public users or researchers searching for relevant information, and also cataloguers adding cast and credits, distributors, etc. to moving image records and needing to identify and create links to the correct Person/Organisation Agent records.


Agent(s) may also have relationships to an instance of a specific [Event](../events/index.md) or of an “Other” relationship in connection with the Work, Variant, Manifestation or Item, e.g. cinema of a premiere screening, film classification body, film laboratory, etc. 


A more in depth look at Agents, especially within an RDA/LRM context and looking at relationships with Events, Works, and other elements can be found in the thesis (in Spanish) of Circe Sánchez,[^3] and sections from it (in English) [^4]

[^1]: EN 15907, 5.1 Agent, or relevant parts in RDA/LRM Agent entity and subtypes.
[^2]: For recording the attributes of Agents (e.g. first name, last name, nationality, etc.), refer to authoritative sources such as AACR2, applicable RDA chapters for recording attributes of Persons, Families, and Corporate Bodies(see RDA 2.20.7.3). Functional requirements for authority data: a conceptual model (Patton, Glenn E. 2009. Functional requirements for authority data: a conceptual model. München: K.G. Saur), or tools such as the Virtual International Authority File (VIAF) (viaf.org), Library of Congress Linked Data Service (id.loc.gov), Getty Union List of Artists Names (ULAN),  BnF (France), GND (Germany), Bnelab (Spain), the [Library of Congress Name Authority File](https://web.archive.org/web/20260509205446/https://id.loc.gov/authorities/names.html), or International Standard Name Identifier (ISNI). It is also recommended where possible to register key Agents with any of the aforementioned authority bodies if they are not already included.
[^3]: Sánchez González, C. I. (2025). Available in Spanish [online](https://tesiunamdocumentos.dgb.unam.mx/ptd2025/jul_sep/0876651/Index.html).
[^4]: Sánchez González, C. I. (2026). Sections of the thesis available in English [here](/files/Agents (003) Circe's paper.docx).
