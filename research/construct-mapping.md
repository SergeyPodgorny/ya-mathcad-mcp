# Research Findings: Construct Mapping


## 1. Scalar Variable
- **Path:** `/worksheet/regions/region/math/ml:define`
- **Namespace:** `ml:`
- **Example XML Fragment:**
  ```xml
  <ml:define>
    <ml:id labels="VARIABLE" xml:space="preserve">x</ml:id>
    <ml:real>5</ml:real>
  </ml:define>

**Mathematical Semantics:** Variable name in `<ml:id>`, value in `<ml:real>` (or other math type).


## 2. Matrix

- **Path:** `/worksheet/regions/region/math/ml:define/ml:matrix`
- **Namespace:** `ml:`
- **Example XML Fragment:**

```xml
  <ml:define>
    <ml:id labels="VARIABLE" xml:space="preserve">m</ml:id>
    <ml:matrix rows="2" cols="3">
      <ml:real>1</ml:real><ml:real>3</ml:real><ml:real>3</ml:real>
      <ml:real>3</ml:real><ml:real>2</ml:real><ml:real>4</ml:real>
    </ml:matrix>
  </ml:define>
```

**Mathematical Semantics:** Dimensions are defined by the `rows` and `cols` attributes. Values are listed sequentially as `<ml:real>` (or other types) children, in row-major order.

## 3. Solve Block

- **Path:** `/worksheet/regions/region/solveblock/regions/region`
- **Namespaces:** Default (`ws:`) for regions, `ml:` for math content.
- **Example XML Fragment:**

```xml
<solveblock>
  <regions>
    <region solve-block-category="guess-value">
      <math>
        <ml:define>
          <ml:id>y</ml:id><ml:real>1</ml:real>
        </ml:define>
      </math>
    </region>
    <region solve-block-category="constraint">
      <math>
        <ml:apply>
          <ml:equal />
          <ml:id>y</ml:id>
          <ml:apply>
            <ml:plus />
            <ml:id>x</ml:id>
            <ml:apply><ml:mult /><ml:real>5</ml:real><ml:id>x</ml:id></ml:apply>
          </ml:apply>
        </ml:apply>
      </math>
    </region>
    <region solve-block-category="solver">
      <math>
        <ml:eval>
          <ml:apply>
            <ml:id labels="KEYWORD"
                   algorithm="autoSelect-nonlinearLevenbergMarquardt">Find</ml:id>
            <ml:sequence>
              <ml:id>x</ml:id>
              <ml:id>y</ml:id>
            </ml:sequence>
          </ml:apply>
        </ml:eval>
      </math>
    </region>
  </regions>
</solveblock>
```

**Mathematical Semantics:** Components are strictly separated by the `solve-block-category` attribute. No text parsing of `:=` or `=` is required.

## 4. Programming Region

- **Path:** `/worksheet/regions/region/math/ml:define/ml:program`
- **Namespace:** `ml:`
- **Example XML Fragment:**

```xml
<ml:program>
  <ml:localDefine>
    <ml:id labels="VARIABLE">x</ml:id>
    <ml:real>5</ml:real>
  </ml:localDefine>
  <ml:for>
    <ml:id labels="VARIABLE">i</ml:id>
    <ml:range>
      <ml:sequence>
        <ml:real>0</ml:real>
        <ml:real>1</ml:real>
      </ml:sequence>
      <ml:real>10</ml:real>
    </ml:range>
    <ml:program>
      <ml:if>
        <ml:test>
          <ml:apply>
            <ml:lessThan />
            <ml:id>i</ml:id>
            <ml:id>x</ml:id>
          </ml:apply>
        </ml:test>
        <ml:then>
          <ml:program>
            <ml:localDefine>
              <ml:id>y</ml:id>
              <ml:id>i</ml:id>
            </ml:localDefine>
          </ml:program>
        </ml:then>
      </ml:if>
    </ml:program>
  </ml:for>
  <ml:id>y</ml:id>
</ml:program>
```

**Mathematical Semantics:** Control structures are nested XML elements. The last child of `<ml:program>` is the return value.

## 5. Expression
- **Path:** `/worksheet/regions/region/math/ml:define` (assigned) or `/worksheet/regions/region/math/ml:apply (bare, if present)`.
- **Namespace**: `ml:`
- **Example XML Fragment:**
```xml
<math resultRef="2">
  <ml:define>
    <ml:id labels="VARIABLE" xml:space="preserve">x</ml:id>
    <ml:apply>
      <ml:plus />
      <ml:apply>
        <ml:mult />
        <ml:real>10</ml:real>
        <ml:id labels="VARIABLE" label-is-contextual="true" xml:space="preserve">y</ml:id>
      </ml:apply>
      <ml:id labels="VARIABLE" label-is-contextual="true" xml:space="preserve">u</ml:id>
    </ml:apply>
  </ml:define>
</math>
```


## 6. Function
- **Path:** `/worksheet/regions/region/math/ml:define`
- **Namespace**: `ml:`
- **Example XML Fragment:**
```xml
  <ml:define>
    <ml:function>
      <ml:id labels="VARIABLE" xml:space="preserve">x</ml:id>
      <ml:boundVars>
        <ml:id labels="VARIABLE" xml:space="preserve">y</ml:id>
      </ml:boundVars>
    </ml:function>
    <ml:apply>
      <ml:mult />
      <ml:real>10</ml:real>
      <ml:id labels="VARIABLE" label-is-contextual="true" xml:space="preserve">y</ml:id>
    </ml:apply>
  </ml:define>
```

## 7. Vector
- **Path:** `/worksheet/regions/region/math/ml:define/ml:matrix`
- **Namespace**: `ml:`
- **Example XML Fragment:**
```xml
  <ml:define>
    <ml:id labels="VARIABLE" xml:space="preserve">m</ml:id>
    <ml:matrix rows="3" cols="1">
      <ml:real>1</ml:real>
      <ml:real>2</ml:real>
      <ml:real>3</ml:real>
    </ml:matrix>
  </ml:define>
```

## 8. Empty Document


- **Path:** `/worksheet/regions`
- **Namespace:** Default `ws:`
- **Example XML Fragment:**

```xml
<worksheet ...>
    <regions />
  </worksheet>
```
