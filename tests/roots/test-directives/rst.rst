In reStructuredText
===================

Timeline
--------

.. timeline::

   .. timeline-item:: First <b>&"
      :date: Date <b>&"
      :place: Place <b>&"
      :badge: Badge <b>&"
      :name: first-item

      The first body, with a `link <https://example.org/first>`_.

      - one
      - two

   .. timeline-item:: Second
      :name: second-item

      The second body.

   .. A commented-out item is left out without a word.

   .. timeline-item:: Third

      The third body.

Compact
-------

.. timeline::
   :compact:

   .. timeline-item:: Compact one

      Body.

   .. timeline-item:: Compact two

      Body.

One item
--------

.. timeline::

   .. timeline-item:: Alone

      Body.

List
----

.. list::

   .. list-row::

      **Row one** <b>&"

      A line about the row, with :badge:`Row badge`.

      `A row link <https://example.org/row>`_

      .. A comment in a row is not one of its columns.

   .. list-row::

      Row two

   .. A commented-out row is left out without a word.

Badge
-----

A sentence with :badge:`New <b>&"` inside it.

Nested
------

.. timeline::

   .. timeline-item:: Holding a list

      .. list::

         .. list-row::

            Nested row
